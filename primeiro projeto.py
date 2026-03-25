print("Controle Financeiro")

nome = input("Digite seu nome: ")
print(f"Bem-vindo, {nome}!")

saldo = 0.0

def adicionar_receita():
    global saldo 
    valor = float(input("digite o valor da receita: "))
    saldo += valor
    print ("receita adicionada com sucesso")

def remover_dinheiro():
    global saldo
    valor = float(input("Digite o valor para remover: "))
    if valor > saldo:
        print("Saldo insuficiente!")
    else:
        saldo -= valor
        print("Dinheiro removido com sucesso!")

def ver_saldo():
        print(f"Seu saldo atual é: R$ {saldo:.2f}")

while True:
    print("\n1 - Adicionar receita")
    print("2 - Remover dinheiro")
    print("3 - Ver saldo")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        adicionar_receita()
    elif opcao == "2":
        remover_dinheiro()
    elif opcao == "3":
        ver_saldo() 
    elif opcao == "4":
        print("Saindo do programa...")
        break
    else:
        print("Opção inválida!")