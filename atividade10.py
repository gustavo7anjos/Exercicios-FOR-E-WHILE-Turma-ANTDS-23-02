status = ["online", "offline","online" , "offline"]
contador = 0
for s in status:
    if s == "online":
        contador += 1
print("Total de usuários online:", contador)
