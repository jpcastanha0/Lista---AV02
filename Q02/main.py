from conversor import *

print("Conversor de Temperatura")
print("1. Celsius para Fahrenheit")
print("2. Fahrenheit para Celsius")
opcao = int(input("Escolha uma opção (1 ou 2): "))

if opcao == 1:
    celsius = float(input("Digite a temperatura em Celsius: "))
    fahrenheit = celsius_fahrenheit(celsius)
    print(f"{celsius}°C equivalem a {fahrenheit:.2f}°F")
elif opcao == 2:
    fahrenheit = float(input("Digite a temperatura em Fahrenheit: "))
    celsius = fahrenheit_celsius(fahrenheit)
    print(f"{fahrenheit}°F equivalem a {celsius:.2f}°C")
else:
    print("Opção inválida.")