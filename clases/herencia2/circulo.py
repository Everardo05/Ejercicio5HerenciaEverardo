from clases.herencia1.figura import Figura

class Circulo(Figura):
    def __init__(self, nombre, radio):
        super().__init__(nombre)
        self.radio = radio
    
    def __str__(self):
        return super().__str__()+" "+self.radio
    
    def Dibujar(self):
        print("Dibujando el circulo")
        
    def EstablecerColor(self):
        print("Estableciendo color del circulo")
        
    def ObtenerColor(self):
        print("Obteniendo el color del circulo")
        