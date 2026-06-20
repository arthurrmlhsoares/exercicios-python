# Exercício que pede para o usuário tentar adivinhar o número secreto, caso ele erre, o programa dirá para ele tentar novamente até acertar.

numSecret = 11

def adivinharNumero():
    numUser = int(input('Tente adivinhar o número secreto de 1 a 15: '))
    while numUser != 11:
        numUser = int(input('Você errou, tente novamente: '))
    else:
        print('Parabéns, você acertou o número secreto!')

adivinharNumero()

# Meu código inicial:

# numSecret = 11

# def adivinharNumero():
#   numUser = int(input('Tente adivinhar o número secreto de 1 a 15: '))
#   if numUser != 11:
#       int(input('Você errou, tente novamente: '))
#   else:
#       print('Parabéns, você acertou o número secreto!')

# adivinharNumero()

# Não funcionou porque:

# Se o usuário errasse uma vez e tentasse de novo, onde eu guardaria esse número novo? por isso precisei atualizar a variável numUser com o novo input para conseguir testar esse novo número novamente.

# O if só verifica uma vez, pois eu até podia pedir outro número pro usuário caso ele errasse, mas eu não teria aonde guardar esse numero e ele também não seria testado novamente.

# O certo era usar o while no lugar do if, pois ele verificaria o número que o usuário digitou toda vez até o usuário acertar o número, quando ele acertasse, saíria do while.