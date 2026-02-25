usuarios = []
nome= input("Digite o nome (ou 'sair' para finalizar): ")
while nome.lower() != "sair":
    usuarios.append(nome)
    nome = input("Digite o nome (ou 'sair' para finalizar): ")
print("Usuários cadastrados:")
for usuario in usuarios:
    print("-", usuario)
