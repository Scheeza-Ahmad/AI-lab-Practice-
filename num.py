class Numbers:
    MULTIPLIER = 5
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def add(self):
        return self.x + self.y
    def multiply(self, a):
        return a * Numbers.MULTIPLIER
    def subtract(self, b, c):
        return b - c
    def get_value(self):
        return (self.x, self.y)
    def set_value(self, new_x, new_y):
        self.x = new_x
        self.y = new_y
obj = Numbers(10, 20)
print("Sum:", obj.add())
print("Multiply:", obj.multiply(6))
print("Subtract:", obj.subtract(15, 5))
print("Values:", obj.get_value())
obj.set_value(100, 200)
print("Updated values:", obj.get_value())
