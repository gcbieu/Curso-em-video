import random
nomes = []

print('----Sorteando uma ordem na lista----\n')

for i in range(4):
    nome = input(f'Digite o {i+1}º nome: ')
    nomes.append(nome)
    
print(f'\nNomes para o sorteio: {nomes}\n')
print(f'A ordem de apresentação será:')
random.shuffle(nomes)

for i in range(4):
    print(f'{i+1}º {nomes[i]}')