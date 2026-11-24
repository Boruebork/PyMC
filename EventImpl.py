from Event import EventBusSubscriber, SubscribeEvent, GameStartedEvent


@EventBusSubscriber
class EventImpl:
    @staticmethod
    @SubscribeEvent
    def onStart(event : GameStartedEvent):
        print("OMG!!")
        