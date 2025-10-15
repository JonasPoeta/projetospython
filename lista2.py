valores = [] #criando uma lista vazia

for item in range(10,14):
    valores.append(item)

print(valores)

#preenchendo uma lista com dados dinamicos

valores2 = [1,2,4,5,6,48,58,6,1,]


while True:
    num = int(input("Informe um valor numerico qualquer - zero para encerrar: "))

    if num == 0:
        break
    else:
        valores2.append(num)

print("\nPrograma encerrado\n")
print(valores2)

#inserindo e apagando


while True:
    print(valores2)

    print("Deseja apagar um item da lista? 1-sim / 2-não")
    resposta = int(input("Voce quer apagar o ultimo item da lista?"))

    if resposta == 1:
        valores2.pop(num)
    elif resposta==2:
        break

    


