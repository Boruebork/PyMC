from collections.abc import Callable
from inspect import signature


class Event:
    def __init__(self):
        pass

class GameStartedEvent(Event):
    def __init__(self):
        super().__init__()
class GameStoppingEvent(Event):
    def __init__(self):
        super().__init__()
class RegistryEvent(Event):
    def __init__(self):
        super().__init__()
class EventHandler:
    func : Callable = None
    event : Event = None
    def __init__(self, event, function):
        self.event = event
        self.func = function
class EventBus:
    event_handlers : list[EventHandler] = []
    def add(self, handler : EventHandler):
        self.event_handlers.append(handler)
    def post(self, event: Event):
        for handler in self.event_handlers:
            if isinstance(handler.event, event.__class__):
                handler.func()
EVENT_BUS = EventBus()
def SubscribeEvent(func):
    func._subscribed = True
    return func


def EventBusSubscriber(cls):
    print(f"Found EventBusSubscriber class {cls.__name__}")
    for name, attr in cls.__dict__.items():
        if callable(attr) and getattr(attr, "_subscribed", False):

            sig = signature(attr)
            params = list(sig.parameters.values())

            if len(params) != 1:
                raise SyntaxError(
                    f"{attr.__name__} must have exactly ONE parameter (event)"
                )

            param_type = params[0].annotation

            if not isinstance(param_type, type) or not issubclass(param_type, Event):
                raise TypeError(
                    f"{attr.__name__} parameter must be subclass of Event"
                )

            # Register into global bus
            EVENT_BUS.add(attr)

    return cls