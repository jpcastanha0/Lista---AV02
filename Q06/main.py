from conversor_moeda import real_para_dolar, dolar_para_real

def main():
    print("CONVERSOR DE MOEDAS\n")
    try:
        valor = float(input('Digite o valor desejado: '))
        cotacao = float(input('Digite a cotação do dólar: '))
        opcao = input('1- REAL PARA DÓLAR\n2- DÓLAR PARA REAL\nDIGITE A OPÇÃO DESEJADA: ')

        if opcao == "1":
            convertido = real_para_dolar(valor, cotacao)
            print(f'R${valor:.2f} é igual a U${convertido:.2f}')
        if opcao == "2":
            convertido = dolar_para_real(valor, cotacao)
            print(f'U${valor:.2f} é igual a R${convertido:.2f}')
        else:
            convertido = real_para_dolar(valor, cotacao)
            print(f'R${valor:.2f} é igual a U${convertido:.2f}')
            
    except ValueError:
        print('Digite um número!')

main()

