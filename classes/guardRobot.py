from .speakableMixin import SpeakableMixin



class GuardRobot(SpeakableMixin):

    def __init__(self, name):
        super().__init__(name)

    def say(self, str):
        super().say(str)

    def where(self):
        print(f"{self.name} in Guardhouse")


    