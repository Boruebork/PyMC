import Event
from Event import EventBusSubscriber, SubscribeEvent

class TickEvent:
    class Pre(Event.Event):
        pass
    class Post(Event.Event):
        pass