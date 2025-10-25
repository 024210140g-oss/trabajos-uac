class rectangulo:
    def _init_(self, base , altura, color="sin color"):
        self.base= base
        self.altura=altura
        self.color=color

    def calcular_area(self):
        return self.base * self.altura 
    
    def calcular_perimetro(self):
        return 2* (self.base + self.altura)
    
    def mostrar_info (self):
        print (f"base: {self.base}")
        print (f"altura: {self.altura}") 
        print (f"color: {self.color}")
        print (f"area: {rectangulo.calcular_area()}")
        print (f"perimetro: {rectangulo.calcular_perimetro}()")

rectangulo1 = rectangulo(5,7)
rectangulo1.mostrar_info()