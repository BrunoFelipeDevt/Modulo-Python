def calcular_preco_final(preco_original, percentual_desconto):
    valor_desconto = preco_original * (percentual_desconto / 100)
    preco_final = preco_original - valor_desconto
    return preco_final


print("Calculadora de Desconto")
preco = float(input("Digite o preço do produto: R$ "))
desconto = float(input("Digite o percentual de desconto: "))

preco_com_desconto = calcular_preco_final(preco, desconto)
valor_desconto = preco - preco_com_desconto

print(f"Valor do desconto: R$ {valor_desconto:.2f}")
print(f"Preço final: R$ {preco_com_desconto:.2f}")