import math
import shapes from Shape3D

class Shape3D:
    def __init__(self):
        raise NotImplementedError("Abstract class cannot be instantiated")
    def volume(self) -> float:
        raise NotImplementedError("Not implemented for abstract class")
    def area(self) -> float:
        raise NotImplementedError("Not implemented for abstract class")
    
    def print_info(self, Area: int, Volume: int) -> str:
        return (f"Area: {self.Area}, Volume: {self.Volume}")

class Cylinder(Shape3D):
    def __init__(self, radius: float, height: float):
        self.radius = radius
        self.height = height

        def volume(self):
            return math.pi * self.radius**2

        def area(self):
            return 2 * math.pi * self.radius**2 + 2 * math.pi
        

class Cuboid(Shape3D):
    def __init__(self, width: float, length: float, height: float):
        self.width = width
        self.length = length 
        self.height = height

        def volume(self):
            return self.width * self.length * self.height

        def area(self):
            return 2 * self.width * self.length + 2 * self.width * self.height + 2 * self.length * self.height

        class Cube(Cuboid):
            def __init__(self, width: float):
                self.width. = width
                
                
                
                
                
import math

class Shape3D:
    def __init__(self):
        raise NotImplementedError("Abstract class cannot be instantiated")
    def volume(self) -> float:
        raise NotImplementedError("Not implemented for abstract class")
    def area(self) -> float:
        raise NotImplementedError("Not implemented for abstract class")
        
    def print_info(self, Area: int, Volume: int) -> str:
        return (f"Area: {self.Area}, Volume: {self.Volume}")

class Cylinder(Shape3D):
    def __init__(self, radius: float, height: float):
        self.radius = radius
        self.height = height

        def volume(self):
            return math.pi * self.radius**2

        def area(self):
            return 2 * math.pi * self.radius**2 + 2 * math.pi
        

class Cuboid(Shape3D):
    def __init__(self, width: float, length: float, height: float):
        self.width = width
        self.length = length 
        self.height = height

        def volume(self):
            return self.width * self.length * self.height

        def area(self):
            return 2 * self.width * self.length + 2 * self.width * self.height + 2 * self.length * self.height

class Cube(Cuboid):
    def __init__(self, width: float):
        self.width = width
        
        











import math

class Shape3D:

    def __init__(self):
        raise NotImplementedError("Abstract class cannot be instantiated")

    def volume(self) -> float:
        raise NotImplementedError("Not implemented for abstract class")

    def area(self) -> float:
        raise NotImplementedError("Not implemented for abstract class")

    def print_info(self):
        return f"Area: {self.area()}, Volume: {self.volume()}"

class Cylinder(Shape3D):

    def __init__(self, radius: float, height: float):
        self.radius = radius
        self.height = height

    def volume(self) -> float:
        return math.pi * self.radius ** 2 * self.height

    def area(self) -> float:
        return 2*math.pi* pow(self.radius, 2) + 2*math.pi*self.radius*self.height


class Cuboid(Shape3D):

    def __init__(self, width: float, length: float, height: float):
        self.width = width
        self.length = length
        self.height = height

    def volume(self) -> float:
        return self.height * self.length * self.width

    def area(self) -> float:
        return 2*(self.width * self.height + self.width * self.length + self.length * self.height)

class Cube(Cuboid):

    def __init__(self, width: float):
        super().__init__(width, width, width)