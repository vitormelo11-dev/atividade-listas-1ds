import random
alunos = []
quant = int(input("Deseja cadastrar quantos alunos?"))
for i in range(quant):
    aluno_novo = input("Qual o nome do novo cadastro?")
    alunos.append(aluno_novo)
ganhador = random.choice(alunos)

print (f"O ganhador do sorteio é:{ganhador}")