lista = []
quant = int(input("quantos numeros você quer?"))
for i in range(quant):
    numero = int(input("Qual numero você deseja?"))
    lista.append(numero)
print (f"seu maior numero é:{max(lista)}")
