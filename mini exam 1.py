

class Polynomial:
    def __init__(self, coefficients: list):
        self.coef = coefficients
        self.degree = len(self.coef)-1
    def __str__(self):
        return f"Poly[{self.degree}]: {self.coef})"
    def eval(self, x: float)->float:
        result = 0
        for i in range(len(self.coef)):
            result = result + self.coeff[i]*x**i
        return result

class A:
    def __init__(self, data):
        self.data = data
class B(A):
    def __str__(self):
        return f"B: {self.data}"
class C(A):
    def __str__(self):
        return f"C: {self.data}"
class D(A):
    def __str__(self):
        return f"D: {self.data}"
if __name__ == "__main__":
    my_list = [B(1), C(2), D(3)]
    print([str(x) for x in my_list])
