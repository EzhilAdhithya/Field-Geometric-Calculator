import math

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance(self, other_point):
        return math.sqrt((self.x - other_point.x)**2 + (self.y - other_point.y)**2)

    def __represent__(self):
        return f"Point({self.x}, {self.y})"

class Line:
    def __init__(self, point1, point2):
        self.point1 = point1
        self.point2 = point2

    def length(self):
        return self.point1.distance(self.point2)

    def __represent__(self):
        return f"Line({self.point1}, {self.point2})"

class Square:
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2

    def perimeter(self):
        return 4 * self.side

    def __represent__(self):
        return f"Square({self.side})"

class Rectangle:
    def __init__(self, bottom_left, width, height):
        self.bottom_left = bottom_left
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def __represent__(self):
        return f"Rectangle({self.bottom_left}, {self.width}, {self.height})"

class Circle:
    def __init__(self, center, radius):
        self.center = center
        self.radius = radius

    def area(self):
        return math.pi * (self.radius ** 2)

    def circumference(self):
        return 2 * math.pi * self.radius

    def __represent__(self):
        return f"Circle({self.center}, {self.radius})"

class Distance:
    def __init__(self, point1, point2):
        self.point1 = point1
        self.point2 = point2

    def distance(self):
        return math.sqrt((self.point1.x - self.point2.x)**2 + (self.point1.y - self.point2.y)**2)

def main():
    print("Geometric Calculator")
    
    context = {}
    
    while True:
        try:

            command = input("> ")

            if command.lower() == "exit":
                break
            
            result = eval(command, {}, context)
            
            if result is not None:
                print(result)
            
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()




