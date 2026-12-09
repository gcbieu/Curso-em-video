salario = float(input('Digite seu salario: ').strip())

aumento1 = salario * 0.10
aumento2 = salario * 0.15

if salario > 1250:
    print(f'Aumento de 10%: R${salario + aumento1:.2f}')
else:
    print(f'Aumento de 15%: R${salario + aumento2:.2f}')