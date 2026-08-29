nomes = []
quantidade_alunos = 0
quantidade_professores = 0
quantidade_funcionarios = 0

while True:
    quantidade_cadastros = int(input("Quantos cadastros deseja fazer? "))

    for numero_cadastro in range(quantidade_cadastros):

        nome = input(f"\nDigite o nome do cadastro {numero_cadastro + 1}: ")
        idade = int(input("Digite a idade: "))

        if idade < 18:
            print("Cadastro não permitido. Idade mínima: 18 anos.")
            continue

        print("1 - Aluno")
        print("2 - Professor")
        print("3 - Funcionário")

        tipo_cadastro = int(input("Escolha o tipo de cadastro: "))

        match tipo_cadastro:
            case 1:
                categoria = "Aluno"
                quantidade_alunos += 1

            case 2:
                categoria = "Professor"
                quantidade_professores += 1

            case 3:
                categoria = "Funcionário"
                quantidade_funcionarios += 1

            case _:
                print("Tipo de cadastro inválido.")
                continue

        nomes.append(nome)

        print(f"Cadastro realizado: {nome} - {categoria}")

    continuar = input("\nDigite 'sair' para encerrar ou qualquer tecla para continuar: ")

    if continuar.lower() == "sair":
        break


print("\n===== RESULTADO FINAL =====")

print(f"Quantidade total de cadastros: {len(nomes)}")
print(f"Quantidade de alunos: {quantidade_alunos}")
print(f"Quantidade de professores: {quantidade_professores}")
print(f"Quantidade de funcionários: {quantidade_funcionarios}")

print("\nLista de nomes cadastrados:")

for nome_cadastrado in nomes:
    print(f"- {nome_cadastrado}")