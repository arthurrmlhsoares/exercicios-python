# Exercício que pede para o usuário digitar 10 números, e ao final, mostrará quais números que o usuário digitou eram pares, ímpares, positivos ou negativos.

numPar = 0
numImpar = 0
numPositivo = 0 
numNegativo = 0



for contador in range(10):
    numUser = int(input('Digite um número: '))

    if numUser % 2 == 0:
        numPar = numPar + 1
    else:
        numImpar = numImpar + 1

    if numUser > 0:
        numPositivo = numPositivo + 1
    elif numUser < 0:
        numNegativo = numNegativo + 1

print('Números pares: ' , numPar)
print('Números ímpares: ' , numImpar)
print('Números positivos: ', numPositivo)
print('Números negativos: ', numNegativo)

# Meu raciocínio melhorou muito de ontem pra hoje. Passei menos tempo nesse exercício do que no exercício 1, porém ainda tenho algumas coisas pra melhorar.

# Meu único problema ainda está sendo com as variáveis. As vezes tenho dificuldade em entender onde criar uma variável e qual valor inicial dar pra ela.

# Tirando isso, estou conseguindo entender melhor a lógica dos exercícios.