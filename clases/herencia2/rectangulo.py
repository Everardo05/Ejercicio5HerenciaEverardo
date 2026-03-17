from clases.herencia1.figura import Figura

class Rectangulo(Figura):
    def __init__(self, nombre, base, altura):
        super().__init__(nombre)
        self.base = base
        self.altura=altura
    
    def __str__(self):
        return super().__str__()+" "+self.base+" "+self.altura
    
    def Dibujar(self):
        print("Dibujando el rectangulo")
        
    def EstablecerColor(self):
        print("Estableciendo color del rectangulo")
        
    def ObtenerColor(self):
        print("Obteniendo el color del rectangulo")
        