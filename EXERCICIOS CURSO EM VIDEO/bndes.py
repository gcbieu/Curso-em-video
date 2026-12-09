nums = []

for i in range (3):
    num = int(input(f'Digite o {i+1}º número de 30: '))
    nums.append(num)

print(f'Grupo A: {nums % 3 == 0}')
print(f'Grupo B: {nums % 3 == 0}')

if grupoA > grupoB:
    print(f'grupo A venceu com soma {soma}')
else: 
    print(f'grupo B venceu com soma {soma}')

print(f'Empate com Soma {soma}')