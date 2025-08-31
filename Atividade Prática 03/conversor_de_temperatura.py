temperatura = float(input("Digite o valor da temperatura: "))
unidade_origem = input("Digite a unidade de origem (C, F ou K): ").upper()
unidade_destino = input("Digite a unidade de destino (C, F ou K): ").upper()

if unidade_origem == "F":
    temp_celsius = (temperatura - 32) * 5/9
elif unidade_origem == "K":
    temp_celsius = temperatura - 273.15
else:  
    temp_celsius = temperatura


if unidade_destino == "F":
    temp_final = temp_celsius * 9/5 + 32
elif unidade_destino == "K":
    temp_final = temp_celsius + 273.15
else: 
    temp_final = temp_celsius

print(f"Temperatura convertida: {temp_final:.2f}°{unidade_destino}")