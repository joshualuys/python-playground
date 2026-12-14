class Point:
    def __init__(self, x: float, y: float):
        """Initialize a point with x and y coordinates."""
        # Your implementation here
        self.x = x
        self.y = y
    
    def distance_to(self, other: 'Point') -> float:
        """Calculate Euclidean distance to another point."""
        # Your implementation here
        dx = self.x - other.x
        dy = self.y - other.y
        return (dx*dx+dy*dy)**0.5
    
    def translate(self, dx: float, dy: float):
        """Move the point by dx and dy."""
        # Your implementation here
        self.x = self.x + dx
        self.y = self.y + dy
    
    def __str__(self) -> str:
        """Return string representation as (x, y)."""
        # Your implementation here
        return '('+ str(self.x)+', '+ str(self.y)+ ')'

class Rectangle:
    def __init__(self, bottom_left: Point, width: float, height: float):
        """Initialize rectangle with bottom-left corner, width, and height."""
        # Your implementation here
        self.bottom_left = bottom_left
        self.width = width
        self.height = height
    
    def area(self) -> float:
        """Calculate and return the area of the rectangle."""
        # Your implementation here
        return self.width*self.height
    
    def perimeter(self) -> float:
        """Calculate and return the perimeter of the rectangle."""
        # Your implementation here
        return 2*self.width + 2*self.height
    
    def contains_point(self, point: Point) -> bool:
        """Check if the given point is inside the rectangle."""
        # Your implementation here
        return (self.bottom_left.x <= point.x <= self.bottom_left.x + self.width
        and
        self.bottom_left.y <= point.y <= self.bottom_left.y + self.height)
    
    def __str__(self) -> str:
        """Return string representation of the rectangle."""
        # Your implementation here
        pass

#Test cases:

p1 = Point(0, 0)
p2 = Point(3, 4)
print(p1.distance_to(p2))  # 5.0

rect = Rectangle(Point(0, 0), 5, 3)
print(rect.area())         # 15.0
print(rect.perimeter())    # 16.0
print(rect.contains_point(Point(2, 1)))  # True
