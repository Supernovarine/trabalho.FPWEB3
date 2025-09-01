print("Bem vindo à Empresa da Daneila Silveira Varine")

lista_funcionarios = []
id_global = 5313924

def cadastrar_funcionario(id):
    print("\nCadastro de Funcionário:")
    nome = input("Nome: ")
    setor = input("Setor: ")
    try:
        salario = float(input("Salário: "))
    except ValueError:
        print("Salário inválido. Cadastro cancelado.\n")
        return

    funcionario = {
        "id": id,
        "nome": nome,
        "setor": setor,
        "salario": salario
    }

    lista_funcionarios.append(funcionario.copy())
    print(f"Funcionário {nome} cadastrado com sucesso! (ID: {id})\n")

def consultar_funcionarios():
    while True:
        print("\n--- CONSULTA DE FUNCIONÁRIOS ---")
        print("1. Consultar Todos")
        print("2. Consultar por Id")
        print("3. Consultar por Setor")
        print("4. Retornar ao menu")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            print("\nFuncionários cadastrados:")
            for f in lista_funcionarios:
                print(f"ID: {f['id']} | Nome: {f['nome']} | Setor: {f['setor']} | Salário: R$ {f['salario']:.2f}")
        elif opcao == "2":
            try:
                id_busca = int(input("Digite o ID do funcionário: "))
                encontrado = False
                for f in lista_funcionarios:
                    if f["id"] == id_busca:
                        print(f"ID: {f['id']} | Nome: {f['nome']} | Setor: {f['setor']} | Salário: R$ {f['salario']:.2f}")
                        encontrado = True
                if not encontrado:
                    print("Funcionário não encontrado.")
            except ValueError:
                print("ID inválido.")
        elif opcao == "3":
            setor_busca = input("Digite o setor: ")
            encontrados = [f for f in lista_funcionarios if f["setor"].lower() == setor_busca.lower()]
            if encontrados:
                for f in encontrados:
                    print(f"ID: {f['id']} | Nome: {f['nome']} | Setor: {f['setor']} | Salário: R$ {f['salario']:.2f}")
            else:
                print("Nenhum funcionário encontrado neste setor.")
        elif opcao == "4":
            return  # Volta ao menu principal
        else:
            print("Opção inválida. Tente novamente.")

def remover_funcionario():
    while True:
        try:
            id_remover = int(input("Digite o ID do funcionário a ser removido: "))
            encontrado = False
            for f in lista_funcionarios:
                if f["id"] == id_remover:
                    lista_funcionarios.remove(f)
                    print(f"Funcionário ID {id_remover} removido com sucesso.\n")
                    encontrado = True
                    return
            if not encontrado:
                print("Id inválido. Tente novamente.\n")
        except ValueError:
            print("Digite um número válido para ID.\n")

while True:
    print("\n--- MENU PRINCIPAL ---")
    print("1. Cadastrar Funcionário")
    print("2. Consultar Funcionário")
    print("3. Remover Funcionário")
    print("4. Encerrar Programa")
    opcao_menu = input("Escolha uma opção: ")

    if opcao_menu == "1":
        cadastrar_funcionario(id_global)
        id_global += 1
    elif opcao_menu == "2":
        consultar_funcionarios()
    elif opcao_menu == "3":
        remover_funcionario()
    elif opcao_menu == "4":
        print("Programa encerrado.")
        break
    else:
        print("Opção inválida. Tente novamente.")
