from .movableMixin import MovableMixin
from .speakableMixin import SpeakableMixin

class DeliveryRobot(MovableMixin, SpeakableMixin):

    def __init__(self, name):
        super().__init__(name)

    def say(self, my_str):
        super().say(my_str)

    def move(self, x, y):
        super().move(x, y)
    
    def where(self):
        super().where()
