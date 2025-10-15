#Criando uma lista
numeros = [3,5,8,10,14]

#print(type(lista))

print(numeros)

numeros[2] = 15

numeros

for item in numeros:
    print(item)


#inserindo valoes na lista
numeros.append(23)

print(numeros)

#Adcionando item em qualquer lugar
numeros.insert(2,90) #Iremos inserir o valor 90 no indice 2
print(numeros)

#removendo item da lista
numeros.pop() #removendo item do final da lista
print(numeros)