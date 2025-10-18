def contar_palavra(frase, palavra):
    frase_minuscula = frase.lower()
    palavra_minuscula = palavra.lower()
    palavras_frase = frase_minuscula.split()
    quantidade = palavras_frase.count(palavra_minuscula)
    return quantidade

frase = input("Digite uma frase: ")
palavra = input("Digite uma palavra para buscar: ")

quantidade = contar_palavra(frase, palavra)
print(quantidade)