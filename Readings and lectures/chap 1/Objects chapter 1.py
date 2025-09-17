"""Objects"""

from typing import Tuple
from numbers import Number


class Point:
 """An (x,y) coordinate pair"""
 def __init__(self, x: Number, y: Number):
     self.x = x
     self.y = y
 def move(self, d: "Point") -> "Point":
    """(x,y).move(dx,dy) = (x+dx, y+dy)"""
    x = self.x + d.x
    y = self.y + d.y
    return Point(x,y)


p = Point(3,4)
v = Point(5,6)
m = p.move(v)
print(f"m has x coordinate {m.x} and y coordinate {m.y}")

#move_point((3,4),(5,6))
        
#p = Point(5,3)
#print(f"p has x coordinate {p.x} and y coordinate {p.y}")


class Pet:
 def __init__(self, kind: str, name: str):
     self.species = kind
     self.called = name

 def rename(self, new_name):
     self.called = new_name

my_pet = Pet("canis familiaris", "fido")

