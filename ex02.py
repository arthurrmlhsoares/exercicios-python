# Exercício que ao digitar um número, soma todos os anteriores até ele.

# Exemplo: Se digitar 5, a saída será 15, pois: 1 + 2 + 3 + 4 + 5 = 15.

numero = int(input('Digite um número: '))

soma = 0

for contador in range(1, numero +1):
    soma = soma + contador

print(soma)


# Meu código antes:

# numero = int(input('Digite um número: '))

# soma = 0

# for contador in range(1, numero):
#     soma = soma + numero

# print(soma)


# O que eu estava fazendo de errado era:

# o meu range terminava em numero, mas aí terminaria um numero antes do numero que o usuário digitou, então eu tinha que acrescentar o + 1, porque aí sim terminaria no numero que o usuario digitou.

# Outra coisa, soma recebia o número digitado em todas as voltas do loop, porque numero nunca mudava. Quem mudava era contador.