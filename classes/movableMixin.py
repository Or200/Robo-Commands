from .robot import Robot

class MovableMixin(Robot):

    def __init__(self, name):
        super().__init__(name)
        self.place = (0, 0)

    def move(self, x, y):
        old_move = self.place
        self.place = (x, y)
        print(f"{self.name} move from {old_move} to {x, y}")

    def where(self):
        print(self.place)

    
    