class Point:
    def __init__(self, x, y) -> None:
        self.x = x
        self.y = y

    def sum(self, point):
        return Point((self.x + point.x), (self.y + point.y) )
    

    def get_point(self):
        print(f"X is {self.x} Y is {self.y}")

    def __add__(self, p):
        return Point((self.x + p.x), (self.y + p.y))



p1 = Point(3,2)
p2 = Point(6,3)

p = p1.sum(p2)

p.get_point()

## since we had __add_ define we will be able to call +  on Point instance
p = p1 + p2

p.get_point()
