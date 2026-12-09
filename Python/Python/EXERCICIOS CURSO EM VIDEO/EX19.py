print('----Sorteando uma ordem----')
import random

nomes = []

for i in range(4):
    nome = input(f'Digite o {i+1}º nome: ')
    nomes.append(nome)

print(f'\n{nomes}')
sorteio = random.choice(nomes)

print(f'Nome sorteado: {sorteio}')