def calcular_imposto():
    produto = int(input("qual o valor do produto? "))
    imposto = int(input("qual o valor do imposto? "))

    imposto1 = imposto / 100
    valor = produto + (produto * imposto1)
    return valor
print(f"o valor do produto com imposto é: {calcular_imposto()}")