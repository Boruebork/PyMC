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
def SubscribeEvent(func):
    func._subscribed = True
    return func
def EventBusSubscriber(cls):
    cls._collected = []

    for name, attr in cls.__dict__.items():
        if callable(attr) and getattr(attr, "_subscribed", False):
            if len(signature(attr)) != 1:
                raise SyntaxError("An event listener should only have one argument, the subclass of an Event class!")
            if issubclass(signature(attr)[0], Event):
                pass
            cls._collected.append(attr)

    return cls