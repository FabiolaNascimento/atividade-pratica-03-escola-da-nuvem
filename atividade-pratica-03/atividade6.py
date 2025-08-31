# Calculadora de Comissão

nome = input("Digite o nome do vendedor: ")
salario_fixo = float(input("Digite o salário fixo: R$ "))
vendas = float(input("Digite o total de vendas no mês: R$ "))

comissao = vendas * 0.15
total = salario_fixo + comissao

print(f"Vendedor: {nome}")
print(f"Salário fixo: R$ {salario_fixo:.2f}")
print(f"Total de vendas: R$ {vendas:.2f}")
print(f"Total a receber: R$ {total:.2f}")
