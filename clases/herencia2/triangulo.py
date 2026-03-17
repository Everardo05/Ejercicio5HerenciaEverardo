from clases.herencia1.figura import Figura

class Triangulo(Figura):
    def __init__(self, nombre, punto1, punto2):
        super().__init__(nombre)
        self.punto1 = punto1
        self.punto2=punto2 
    
    def __str__(self):
        return super().__str__()+" "+self.punto1+" "+self.punto2
    
    def Dibujar(self):
        print("Dibujando el triangulo")
        
    def EstablecerColor(self):
        print("Estableciendo color del triangulo")
        
    def ObtenerColor(self):
        print("Obteniendo el color del triangulo")
        