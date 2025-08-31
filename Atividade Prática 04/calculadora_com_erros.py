while True:
    try:
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))
        operacao = input("Digite a operação (+, -, *, /): ")

        if operacao == '+':
            resultado = num1 + num2
            print(f"Resultado: {resultado}")
            break
        elif operacao == '-':
            resultado = num1 - num2
            print(f"Resultado: {resultado}")
            break
        elif operacao == '*':
            resultado = num1 * num2
            print(f"Resultado: {resultado}")
            break
        elif operacao == '/':
            if num2 == 0:
                print("Erro: Divisão por zero não permitida.")
            else:
                resultado = num1 / num2
                print(f"Resultado: {resultado}")
                break
        else:
            print("Erro: Operação inválida. Use +, -, * ou /.")
    except ValueError:
        print("Erro: Entrada inválida. Digite números válidos.")