L = []
quanto = int(input("quantas numeros você deseja adicionar?"))
for i in range(quanto):
    L.append(int(input("fale o numero que você deseja: ")))
maior = max(L)
menor = min(L)
media = (menor * maior)**(1/2)
print (media)