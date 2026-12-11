agenda = []
while True:
    cpf = int(input("Qual seu cpf? "))
    nome = input("Qual seu nome? ")
    idade = int(input("Qual sua idade? "))
    telefone = int(input("Qual seu telefone? "))
    if cpf or nome or idade or telefone == []:
        break
agenda.append(cpf)
agenda.append(nome)
agenda.append(idade)
agenda.append(telefone)
for agenda,dados in cpf.items():
     print (f"cpf: {cpf} Nome: {nome} Dados: {idade} Telefone: {telefone}")
print (f"Seu Cpf é: {cpf},Seu nome e: {nome},Sua idade e: {idade},Seu telefone e: {telefone}")