numeros = []
pares = 0
impares = 0

quantidade = int(input("Quantos números deseja digitar? "))

for i in range(quantidade):
    numero = int(input(f"Digite o {i + 1} número inteiro: "))
    numeros.append(numero)

for numero in numeros:
    if numero % 2 == 0:
        pares += 1
    else:
        impares += 1

print("Números digitados:" ,numeros)
print("Quantidade de números pares:" ,pares)
print("Quantidade de números ímpares:" ,impares)
