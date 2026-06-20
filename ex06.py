# Exercício que pede ao usuário 5 notas, soma e divide pela quantidade de notas, caso a média seja maior ou igual a 7, exibe uma mensagem dizendo que o aluno foi aprovado.
soma = 0

for contador in range(5):
    nota = int(input('Digite as notas: '))
    soma = soma + nota

media = soma / 5
    
if media >= 7:
    print(f'Sua média é {media}, você foi aprovado!')
else:
    print(f'Sua média é {media}, você está reprovado!')