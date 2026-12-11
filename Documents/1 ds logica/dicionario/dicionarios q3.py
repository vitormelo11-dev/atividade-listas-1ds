pessoas={"nome1": [], "idade1": [], "cpf1": []}
menores={"nome1": []}
quant = int(input("quantas pessoas você deseja adicionar? "))
for i in range(quant):
    nome = input("Qual o nome da pessoa? ")
    idade = int(input("Qual a idade da pessoa? "))
    cpf = int(input("Qual o cpf da pessoa? "))
    pessoas["nome1"].append (nome)
    pessoas["idade1"].append (idade)
    pessoas["cpf1"].append (cpf)

    if idade < 18:
        menores["nome1"].append(nome)
print(f"As informações das pessoas são: {pessoas}")
print(f"Pessoas menores de idade: {menores['nome1']}")