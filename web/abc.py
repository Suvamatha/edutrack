class Shape:
    def calc_area(self):
        pass

class Rectangle(Shape):
    def __init__(self,length,width):
        self.length = length
        self.width = width
    
    def calc_area(self):
        area = self.length * self.width
        print("Area of Rectangle: ",area)


class Circle(Shape):
    def __init__(self,radius):
        self.radius = radius

    def calc_area(self):
        area = (22/7) * (self.radius**2)
        print("Area of circle:",area)

def main():
    r1 = Rectangle(5,10)
    r1.calc_area()
    c1 = Circle(4)
    c1.calc_area()

main()