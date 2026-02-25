usuarios = []

opcao= 0

while opcao != 3:
    print("Menu:")
    print("1. Cadastrar usuário")
    print("2. Listar usuários")
    print("3. Sair")
    opcao = int(input("Escolha uma opção: "))
    
    if opcao == 1:
        nome = input("Digite o nome do usuário: ")
        usuarios.append(nome)
        print("Usuário cadastrado com sucesso!")
    elif opcao == 2:
        print("Usuários cadastrados:")
        for usuario in usuarios:
            print("-", usuario)
    elif opcao == 3:
        print("Saindo do programa...")
    else:
        print("Opção inválida. Tente novamente.")