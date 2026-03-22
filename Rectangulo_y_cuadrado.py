class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

class Rectangle:
    def __init__(self, width: float, height: float, center: Point):
        self.width = width
        self.height = height
        self.center = center

    def compute_area(self):
        return self.width * self.height
    
    def compute_perimeter(self):
        return (self.height + self.width) *2
    
class Square(Rectangle):
    def __init__(self, width, center: Point):
        super().__init__(width, width, center)

#Abajo se ingresan los valores para el rectangulo: ancho, alto y centro con coordenadas

rec = Rectangle(3, 8, Point(1, 3))
print("Valores del rectangulo:")
print("Centro: ", rec.center.x, rec.center.y)
print("Area: ", rec.compute_area())
print("Perimetro: ", rec.compute_perimeter())

#Abajo se ingresan los valores para el cuadrado: ancho y centro con coordenadas

squa = Square(4, Point(5, 3))
print("Valores del cuadrado:")
print("Centro: ", squa.center.x, squa.center.y)
print("Area: ", squa.compute_area())
print("Perimetro: ", squa.compute_perimeter())