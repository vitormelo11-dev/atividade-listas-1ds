pi = 3.14
def calculo_area_circulo():
    raio = float(input("qual o raio? "))
    area1 = raio*raio/pi
    return print(f"A area do seu circulo e:{area1}") 
def calculo_area_triangulo():
    base = int(input("Qual o valor da base?"))
    altura = int(input("Qual o valor da altura? "))
    triangulo1 = base*altura/2
    return print (f"A area do seu triangulo e:{triangulo1}")
def calculo_area_retangulo():
    base3 = int(input("Qual o valor da base?"))
    altura3 = int(input("Qual o valor da altura? "))
    retangulo = base3*altura3
    return print (f"A area do seu retangulo e:{retangulo}") 

print("Calculo das areas das figuras geometricas.")
print("1.Circulo")
print("2.Triangulo")
print("3.Retangulo")

escolha = int(input(("Qual figura deseja calcular a area?" )))
if escolha == 1:
    calculo_area_circulo()
if escolha == 2:
    calculo_area_triangulo()
if escolha == 3:
    calculo_area_retangulo()

    
    



