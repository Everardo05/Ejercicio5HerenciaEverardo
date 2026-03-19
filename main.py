from clases.herencia2.circulo import Circulo
from clases.herencia2.rectangulo import Rectangulo
from clases.herencia2.triangulo import Triangulo
from clases.herencia1.figura import Figura 

def main():
    fig=Figura("Cuadrado")
    print()
    print("*********")
    print(fig)
    fig.Dibujar()
    fig.EstablecerColor()
    fig.ObtenerColor()
    
    cir = Circulo("Circulo", "20 cm")
    print()
    print("*********")
    print(cir)
    cir.Dibujar()
    cir.EstablecerColor()
    cir.ObtenerColor()
        
    rec = Rectangulo("Rectangulo", "15 cm","25 cm")
    print()
    print("*********")
    print(rec)
    rec.Dibujar()
    rec.EstablecerColor()
    rec.ObtenerColor()
    
    tri= Triangulo("Triangulo","(3,0)","(5,6)")
    print()
    print("*********")
    print(tri)
    tri.Dibujar()
    tri.EstablecerColor()
    tri.ObtenerColor()
    
if __name__=="__main__":
    main()
    