class SuperClass:
    def __init__(self):
        self.x = 0
 

class SubClass(SuperClass):
    def __init__(self):
        self.y = 1
 

b = SubClass()
print(b.x,b.y)
