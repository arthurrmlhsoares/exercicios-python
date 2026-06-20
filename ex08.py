# Exercício que pede para o usuário digitar 5 números, e ao final, mostrará qual foi o maior número que o usuário digitou.

num = 0

for contador in range(5):
    numUser = int(input('Digite um número: '))
    if numUser > num:
        num = numUser
  
print('O maior número foi', num)

# Não tive muitas complicações nesse código, eu sabia exatamente o que fazer, o unico erro que cometi foi quando fiz: "num = num + numUser" mas depois corrigi pra substituir o valor da variavél num para o valor da variável numUser e quando numUser fosse maior.