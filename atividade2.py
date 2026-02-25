usuario_correto= "admin"
senha_correta= "1234"

for tentativa in range(3):
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    if usuario == usuario_correto and senha == senha_correta:
        print("Login bem-sucedido!")
        break
    if tentativa :
        print("Credenciais inválidas. Tente novamente!")
else:
    print("Acesso bloqueado. Contate o administrador mais gato do mundo no insta @g7anjos.") 