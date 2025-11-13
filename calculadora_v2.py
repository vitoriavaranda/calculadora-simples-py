print("MINHA PRIMEIRA CALCULADORA EM PYTHON")

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

print("\nEscolha a operação:")
print("1: Soma (+)")
print("2: Subtração (-)")
print("3: Multiplicação (*)")
print("4: Divisão (/)")
operacao = input("Digite o número da operação desejada (1-4): ")

if operacao == '1':
    resultado = num1 + num2
    print(f"\nResultado: {resultado}")

elif operacao == '2':
    resultado = num1 - num2
    print(f"\nResultado: {resultado}")

elif operacao == '3':
    resultado = num1 * num2
    print(f"\nResultado: {resultado}")

elif operacao == '4':

    if num2 != 0:
        resultado = num1 / num2
        print(f"\nResultado: {resultado}")
    else:
        print("\nERRO")

else:
    print("\nOpção de operação inválida. Por favor, escolha um número de 1 a 4.")

