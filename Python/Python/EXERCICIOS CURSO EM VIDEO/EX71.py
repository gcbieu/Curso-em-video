cedula = [50, 20, 10, 1]
qtd = 0

print('=='*20)
print('{:^30}'.format('Banco GC'))
print('=='*20)

print('Cédulas disponíveis: R$50, R$20, R$10 e R$1\n')
saque = int(input('Qual o valor do saque? R$ '))

for c in cedula:
    qtd = saque // c
    saque = saque % c

    if qtd > 0:
        print(f'total de {qtd} cédulas de R${c}')

print('==' * 20)
print('\nVolte sempre ao BANCO GC!')