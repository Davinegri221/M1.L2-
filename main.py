import random

elementos  = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
tamanho = int(input("Digite o cuprimento da sua senha: "))
passe = ""

for i in range(tamanho):
    passe += random.choice(elementos)

print(passe)