usuarios= []
opcao= 0

while opcao != 3:
    print("\n1 Cadastrar usuario")
    print("2 Listar usuarios")
    print("3 Sair")
    opcao = int(input("Escolha uma opção: "))
    if opcao == 1:
        usuario = input("Digite o nome do usuario: ")
        usuarios.append(usuario)
        print("Usuario cadastrado com sucesso!")
    elif opcao == 2:
        print("Usuarios cadastrados:")
        for u in usuarios:
            print("-", u)
    elif opcao == 3:
        print("Saindo...")
    else:
        print("Opção inválida. Tente novamente.")
