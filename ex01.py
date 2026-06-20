# Exercício que, ao ser executado, mostra os números de 0 até 10.

def contarAteDez():
    for numero in range (0,11):
        print(numero)

contarAteDez()

# Não fiz desse jeito, preciso usar mais a lógica, quando percebi o que era pra fazer, se tornou muito óbvio, eu estava fazendo assim:

# def contarAteDez():
#  for numero in range (0,11):
#   resultado = numero + 1
#   return resultado

# print(contarAteDez())

# Meu código não funcionou porque:

# Se eu já tinha um for que iria mostar os números de 0 até 10, não faria sentido eu criar "resultado = numero + 1", o for já fazia o que eu precisava.

# E também, return resultado simplesmente encerrava minha função quando dava um, porque eu estava mandando somar o numero com + 1 e depois retornar, então a saída era sempre 1.