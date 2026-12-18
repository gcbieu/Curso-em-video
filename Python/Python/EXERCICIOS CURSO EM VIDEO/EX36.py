valor_casa = float(input('Qual valor da casa? '))
valor_salario = float(input('Qual valor do salário? '))
anos = int(input('Quantidade de anos que sera pago? '))

meses = anos * 12
parcela = valor_casa / meses
limite = valor_salario * 0.30

if parcela > limite:
    print('Empréstimo negado! Parcela de R${parcela:.2f} passa do limite de R${limite:.2f}')
else:
    print(f'Emprestimo de R${parcela:.2f} Aprovado!')