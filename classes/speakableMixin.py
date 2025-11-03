from .robot import Robot

class SpeakableMixin(Robot):

    def __init__(self, name):
        super().__init__(name)

    def say(self, my_str):
        print(f"{self.name} say {my_str}")

   