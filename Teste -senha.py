import random
caracteres = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
comprimento = int(input("Digite o comprimento da senha."))

senha = ""

for i in range(comprimento):
    escolha_de_caracteres = random.choice(caracteres)
    senha += escolha_de_caracteres
    
print("Senha gerada: ", senha)