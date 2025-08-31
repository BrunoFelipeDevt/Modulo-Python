nome = input("Digite o nome do vendedor: ")
salario_fixo = float(input("Digite o salário fixo do vendedor: "))
vendas = float(input("Digite o total de vendas efetuadas pelo vendedor: "))

comissao = 0.15 * vendas
total_receber = salario_fixo + comissao

print(f"Total a receber: R$ {total_receber:.2f}")