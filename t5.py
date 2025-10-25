class Persona:
    def _init_(self, dni, nombre="", edad=0, sexo='H', peso=0, altura=0):
        # Atributos
        self.__dni = dni
        self.__nombre = nombre
        self.__edad = edad
        self.__sexo = sexo
        self.__peso = peso
        self.__altura = altura

    def calcular_imc(self):
        if self.__altura <= 0:
            return "Altura erronea"
        imc = self._peso / (self._altura ** 2)
        if imc < 20:
            return -1  
        elif imc <= 25:
            return 0   
        else:
            return 1   

    def es_mayor_de_edad(self):
        return self.__edad >= 18

    def generar_dni(self):
        if not self._dni or len(str(self._dni)) != 8:
            self.__dni = random.randint(10000000, 99999999)
        return self.__dni

    def _str_(self):
        return (f"DNI: {self._dni}, Nombre: {self.nombre}, Edad: {self._edad}, "
                f"Sexo: {self._sexo}, Peso: {self.peso}, Altura: {self._altura}")

    from persona import Persona

p1 = Persona("", "Mar", 20, "H", 70, 1.75)
p2 = Persona("12345678", "Ana", 16, "M", 55, 1.60)

p1.generar_dni()

print(p1)
print(p2)

print("\nIMC de Mar:", p1.calcular_imc())
print("¿Mar es mayor de edad?", p1.es_mayor_de_edad())