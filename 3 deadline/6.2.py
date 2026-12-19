class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __str__(self):
        return f'({self.x}, {self.y})'
    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)
    def __sub__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x - other.x, self.y - other.y)
    def __mul__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x * other.x, self.y * other.y)
    def __truediv__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x / other.x, self.y / other.y)
    def __abs__(self):
        return Vector(self.x ** 2 + self.y ** 2)
    def __neg__(self):
        return Vector(-self.x, -self.y)
    def __repr__(self):
        return f'({self.x}, {self.y})'
    def __eq__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return (self.x == other.x and self.y == other.y)
    def __ne__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return (self.x != other.x or self.y != other.y)
v1 = Vector(2,3)
v2 = Vector(4,1)
print(v1 + v2)
print(v1 - v2)
print(v1 * 3)
print(v1 * v2)
print(v1 == Vector(2,3))