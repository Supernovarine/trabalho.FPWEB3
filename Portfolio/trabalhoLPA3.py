print("Bem-vindo à Fábrica de Camisetas da Daniela Silveira Varine")

def escolha_modelo():
    while True:
        print("Entre com o modelo desejado:")
        print("MCS - Manga Curta Simples")
        print("MLS - Manga Longa Simples")
        print("MCE - Manga Curta Com Estampa")
        print("MLE - Manga Longa Com Estampa")
        modelo = input(">> ").upper()

        precos = {
            "MCS": 1.80,
            "MLS": 2.10,
            "MCE": 2.90,
            "MLE": 3.20
        }

        if modelo in precos:
            return precos[modelo], modelo
        else:
            print("Escolha inválida, entre com o modelo novamente\n")  # EXIGÊNCIA DE SAÍDA DE CONSOLE 2 de 4

def num_camisetas():
    while True:
        try:
            qtd = int(input("Entre com o número de camisetas: "))
            if qtd > 20000:
                print("Não aceitamos tantas camisetas de uma vez.")
                print("Por favor, entre com o número de camisetas novamente.\n")  # EXIGÊNCIA DE SAÍDA DE CONSOLE 3 de 4
            elif qtd >= 2000:
                return int(qtd * 0.88), qtd  # 12% desconto
            elif qtd >= 200:
                return int(qtd * 0.93), qtd  # 7%
            elif qtd >= 20:
                return int(qtd * 0.95), qtd  # 5%
            else:
                return qtd, qtd  # Sem desconto
        except ValueError: 
            print("Por favor, digite um número inteiro válido.\n")

def frete():
    while True:
        print("\nEscolha o tipo de frete:")
        print("1 - Frete por transportadora - R$ 100.00")
        print("2 - Frete por Sedex - R$ 200.00")
        print("0 - Retirar pedido na fábrica - R$ 0.00")
        opcao = input(">> ")

        if opcao == "1":
            return 100.00
        elif opcao == "2":
            return 200.00
        elif opcao == "0":
            return 0.00
        else:
            print("Opção inválida. Tente novamente.")

# Início do programa
valor_unitario, modelo_escolhido = escolha_modelo()
qtd_com_desconto, qtd_original = num_camisetas()
valor_frete = frete()

total = (valor_unitario * qtd_com_desconto) + valor_frete

# EXIBINDO RESULTADO FINAL
print(f"\nTotal: R$ {total:.2f} (Modelo: {valor_unitario:.2f} * Quantidade(com desconto): {qtd_com_desconto} + frete: {valor_frete:.2f})")