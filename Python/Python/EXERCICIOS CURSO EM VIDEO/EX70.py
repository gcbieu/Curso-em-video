totgasto = tot1000 = precob = 0
nomeb = []

while True:
    print('=' * 10)
    nome = input('Nome do produto: ')
    preco = float(input('Valor do produto: '))
    totgasto += preco
    print('=' * 10)

    resp = ' '
    while resp not in 'SN':
        resp = str(input('Quer continuar? [S/N] ')).strip().upper()[0]

    if resp != 'S':
        break
    if preco >= 1000:
        tot1000 += 1
    if precob == 0 or preco < precob:
        precob = preco
        nomeb = nome

print('\n')
print('=' * 10)
print(f'Total: R${totgasto:.2f}')
print(f'Quantos produtos custam mais de mil? {tot1000}')
print(f'Nome do produto mais barato: {nomeb}')
print('\nFIM DO PROGRAMA')