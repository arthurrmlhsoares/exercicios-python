# Exercício que mostra uma contagem regressiva começando em 10.

def contagemRegressiva():
    for contador in range(10, -1, - 1):
        print(contador)

contagemRegressiva()

print('FIM!')

# Meu código inicial:

# def contagemRegressiva():
#   for contador in range(1, 11):
#       numero = contador - 1
#       print(numero)
 
# contagemRegressiva()

# Eu tentei criar uma contagem regressiva diminuindo o contador manualmente usando contador - 1.

# O meu for estava contando pra frente pois começou em 1 e foi até o 11, então a saída seria em ordem crescente.