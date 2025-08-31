numero_funcionario = int(input("Informe o número do funcionário: "))
horas_trabalhadas = int(input("Informe a quantidade de horas trabalhadas: "))
valor_por_hora = float(input("Informe o valor por hora trabalhada: "))

salario = horas_trabalhadas * valor_por_hora

print(f"Número do Funcionário = {numero_funcionario}")
print(f"Salário = R$  {salario:.2f}")