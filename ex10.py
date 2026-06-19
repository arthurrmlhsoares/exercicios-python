saque = int(input('Digite o valor do saque: '))

for nota in[100, 50, 20, 10, 1]:
    quantidade = saque // nota
    saque = saque % nota
    print('Notas de', nota, ':', quantidade)

# O exercício mais complicado pra mim, eu tinha a ideia em mente, porém não consegui executar, não sabia como usar a lógica ao meu favor, porém consegui entender e aprender com uma ajuda de IA.