def calcular_gorjeta(valor_conta, porcentagem_gorjeta):
    gorjeta = valor_conta * (porcentagem_gorjeta / 100)
    return gorjeta


print("Calculadora de Gorjeta")
valor_conta = float(input("Digite o valor total da conta: R$ "))
porcentagem_gorjeta = float(input("Digite a porcentagem da gorjeta desejada: "))

valor_gorjeta = calcular_gorjeta(valor_conta, porcentagem_gorjeta)
valor_total = valor_conta + valor_gorjeta

print(f"Gorjeta ({porcentagem_gorjeta}%): R$ {valor_gorjeta:.2f}")
print(f"Total a pagar: R$ {valor_total:.2f}")