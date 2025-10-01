print()
print("""
      ▀▀▀▀▀▀▀▀▀▀▀
      """)
print("Sistema Rectangulo")
base = float(input("Ingrese base: "))
altura = float(input("Ingrese altura: "))
area = base * altura/2
perimetro = 2*(base + altura)
print("resultados")
print("Area: ",area.__round__(2))
print("perimetro: ",perimetro.__round__(2))