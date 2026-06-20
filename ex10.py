# Exercício que pede para o usuário digitar um valor para o saque, e depois mostra quantas notas de cada valor serão necessárias para formar esse saque.

# Exemplo: Se o usuário digitar 387, vai aparecer: Notas de 100: 3; Notas de 50: 1; Notas de 20: 1; Notas de 10: 1; Notas de 1: 7.

saque = int(input('Digite o valor do saque: '))

for nota in[100, 50, 20, 10, 1]:
    quantidade = saque // nota
    saque = saque % nota
    print('Notas de', nota, ':', quantidade)

# O exercício mais complicado pra mim, eu tinha a ideia em mente, porém não consegui executar, não sabia como usar a lógica ao meu favor, porém consegui entender e aprender com uma ajuda de IA.