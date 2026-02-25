saldo = 1000
saque = float(input("Digite o valor do saque: "))
if saque > saldo:
    print("Saldo insuficiente.")
else:
    saldo -= saque
    print("Saque realizado com sucesso.")
print("Saldo atual:", saldo)