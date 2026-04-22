class Area:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def calculate_area(self):
        return self.length * self.breadth
    
    def calculate_perimeter(self):
        return 2 * (self.length + self.breadth)


# Example Usage
rectangle = Area(5, 3)
print("Area of the rectangle:", rectangle.calculate_area())
print("Perimeter of the rectangle:", rectangle.calculate_perimeter())