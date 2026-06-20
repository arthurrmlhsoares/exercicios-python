# Exercício que mostra todos os números pares de 1 até 50.

for numero in range(1,51):
    if numero % 2 == 0:
        print(numero)

# Esse exercício não teve erros, eu sabia exatamente o que fazer.

# A lógica foi:

# "Vou criar um for que conta de 1 até 50, mas, se numero dividido por 2 não sobrar nada, então eu vou mostrar no print(numero)"

# Eu também poderia ter feito:

# for numero in range(2, 51, 2):
#   print(numero)

# Aqui acontece o seguinte: o meu for começa no 2, vai até o 50, e pula de 2 em 2.