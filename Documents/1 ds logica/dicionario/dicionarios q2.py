
dados_principais = {}
backup = {}
quant = 1

while True:
    dado = input("Digite um dado (Enter para encerrar): ")
    if dado == "":
        break

    dados_principais[quant] = dado
    backup[quant] = dado
    quant += 1

    if len(dados_principais) == 5:
        print("Dados do dicionário principal:", dados_principais)
        dados_principais.clear()

print("Dicionário de backup:", backup)
