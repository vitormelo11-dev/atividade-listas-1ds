palavras = []
cont = int(input("quantas palavras você quer?"))
for i in range(cont):
    palavras.append(input("qual palavra você quer?"))
tamanho = max(palavras,key = len)
print (f"a maior palavra na lista {palavras} e {tamanho}")
