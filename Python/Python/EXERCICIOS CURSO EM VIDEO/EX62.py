print('=='*15)
print(' 10 TERMOS DE UMA PA')
print('=='*15)

a = int(input('Digite o primeiro termo: '))
r = int(input('Digite a razao: '))
total = 0
termo = a
cont = 1
mais = 10

while mais != 0:
    total = total + mais
    while cont <= total:
        print(f'{termo}', end=' -> ')
        termo += r
        cont += 1

    print('PAUSA')
    mais = int(input('Quantos termos deseja mostrar: '))

print('FIM DO ´PROGRAMA')
print('=='*15)