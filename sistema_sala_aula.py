### Desenvolver código para uso em sala de aula que tenha: ###
# TURMA; NOME DO PROFESSOR; 
# NOME DO ALUNO; 4 NOTAS; 
# MÉDIA DO ALUNO; SITUAÇÃO ALUNO ( >= 6 APROVADO)
# Utilizando loop while
# Except para retorno de erro na nota (0 a 10)
# Para sair do loop (fim)


print("\n========== SISTEMA DE NOTAS ==========")
menu = """
[1] Escolha a turma e professor
[2] Cadastrar alunos e notas
[3] Verificar situação alunos
[0] Sair

==> """


#VARIAVEIS
alunos = []
notas_alunos = []

#Função para calcular a média de uma tupla de notas
def calcular_media(notas):
    return sum(notas) / len(notas)

while True:

    opcao = input(menu)

    if opcao == "1":
        turma = input(f"Digite a turma desejada: ")
        professor = input(f"Digite o nome do(a) professor(a): ")

    elif opcao == "2":
        #Solicita o nome dos alunos
        while True:
            nome = input("\nDigite o nome do(a) aluno(a) (ou 'Enter' para sair): ")
            if nome == "":
                break  # Sai do loop se o usuário não digitar nada
            alunos.append(nome)

            notas = []
            for i in range(1, 5):
                while True:
                    try:
                        nota = float(input(f"Digite a {i}ª nota de {nome}: "))
                        if 0 <= nota <= 10:
                            notas.append(nota)
                            break
                        else:
                            print("Erro: Nota deve ser entre 0 e 10. Tente novamente.")
                    except ValueError:
                        print("Erro: Entrada inválida. Digite um número válido.")
            
            notas_alunos.append(tuple(notas))

    elif opcao == "3":
        if 'turma' not in locals() or 'professor' not in locals():
            print("Erro: Turma e professor não foram informados. Escolha a opção [1] antes de verificar a situação dos alunos.\n")
        elif len(alunos) == 0:
            print("Nenhum aluno cadastrado ainda. Cadastre alunos na opção [2].\n")
        
        #Exibição dos resultados   
        print("======= VERIFICAR SITUAÇÃO ALUNOS =======")
        for i in range(len(alunos)):
            media = calcular_media(notas_alunos[i])
            situacao = "Aprovado" if media >= 6 else "Reprovado"
            print(f"\nAluno: {alunos[i]} | Turma: {turma} | Professor: {professor}")
            print(f"Notas: {notas_alunos[i]} | Média: {media:.2f} | Situação: {situacao}")
        print("\n=========================================")
    
    elif opcao == "0":
        break

    else:
        print("Escolha uma opção válida no menu.")
