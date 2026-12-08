# Lista que irá armazenar os 5 números inteiros
lista_numeros = []

# Criamos um laço que vai iterar 5 vezes para receber os 5 números
for i in range(5):
    # Coletamos o valor e inserimos na lista por 5 vezes
    numero = int(input(f'Digite um numero inteiro: '))
    lista_numeros.append(numero)

#Resultado5

print(f'Lista de numeros inserisos: {lista_numeros}')
