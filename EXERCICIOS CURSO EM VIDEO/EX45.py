from random import randint
from time import sleep
lista = ('PEDRA', 'PAPEL', 'TESOURA')
computador = randint(0, 2)

print('-=-'*10)
print('SUAS OPÇÕES')
print('[0] PEDRA')
print('[1] PAPEL')
print('[2] TESOURA ')
usuario = int(input(f'Digite sua escolha: ').strip().upper())

print(f'\nJO')
sleep(1)
print(f'KEN')
sleep(1)
print(f'PÔ')
print('\n')

print('-=-'*10)
print('\n')

print(f'Sua escolha: {lista[usuario]}')
print(f'Computador: {lista[computador]}')

if usuario == computador:
    print(f'\033[1;30;43m Empate! \033[m')
elif (usuario == 0 and computador == 2) or (usuario == 1 and computador == 0) or (usuario == 2 and computador == 1):
    print(f'\033[1;30;42m VOCÊ GANHOU! \033[m')
else:
    print(f'\033[1;30;41m COMPUTADOR GANHOU! \033[m')

print('\n')
print('-=-'*10)


