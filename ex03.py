# Exercício para mostrar a tabuada de um número de 1 até 10.

numTab = int(input('Digite um número para ver sua tabuada: '))


def mostrarTabuada():
    for contador in range(1,11):
        numero = numTab * contador
        print(numTab, 'x', contador, '=', numero)

mostrarTabuada()

# Meu código inicial:

# numTab = int(input('Digite um número para ver sua tabuada: ')) 

# numero = 1 

# def mostrarTabuada():
#   for contador in range(1,11):
#       numero = numTab * contador
         
# print(numTab)

# O que estava errado: 
# a linha "numero = 1" não precisava estar ali, porque seria substituida em "numero = numTab * contador".

# Eu esqueci de chamar a função.

# o print tava fora do loop.