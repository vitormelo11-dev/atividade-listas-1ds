def numeropar():
    inteiros = []
    par = []
    quant = int(input("quantos numeros você quer?"))
    for i in range(quant):
        numero = int(input("Qual numero você deseja?"))
        if numero % 2 == 0:
            par.append(numero)
        else:
            inteiros.append(numero)
    return par
print (f"Os numeros pares são: {numeropar()}")
