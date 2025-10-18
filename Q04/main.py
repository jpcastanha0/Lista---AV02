def impar_par(numero):
    if numero % 2 == 0:
        return 'Par'

    else:
        return 'Ímpar'

numero = int(input("Digite um número: "))
verificacao = impar_par(numero)
print(verificacao)