from collections.abc import Callable

class Event:
    def __init__(self):
        pass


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