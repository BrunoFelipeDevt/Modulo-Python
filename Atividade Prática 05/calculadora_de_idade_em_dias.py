from datetime import date

def calcular_idade_em_dias(ano_nascimento):
    ano_atual = date.today().year
    idade_anos = ano_atual - ano_nascimento
    idade_dias = idade_anos * 365 
    return idade_dias

# Programa principal
print("Calculadora de Idade em Dias")
ano_nascimento = int(input("Digite o ano de nascimento: "))

idade_dias = calcular_idade_em_dias(ano_nascimento)
print(f"A idade em dias é aproximadamente: {idade_dias} dias")