#Forma Condicional 1

senha = 123
"""
while senha != 1234:
    senha = int(input("Informe sua senha: "))

print("Obrigado por usar nosso Sistema")
"""

#Forma Condicional 2

tentativas = 3
while True: 
    senha = input("Informe sua senha: ")

    if senha == "aluno2" and tentativas > 0:
        print("Parabéns, senha correta")
        break

    if tentativas > 0:
        tentativas -= 1

    if tentativas <=0:
        print("Sem tentativas, só lamento")
        break