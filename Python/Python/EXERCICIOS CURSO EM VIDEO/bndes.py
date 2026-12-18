'''grupoA = []
grupoB = []

for i in range (4):
    num = int(input(f'Digite o {i+1}º número de 30: '))

    if num % 3 == 0:
        grupoA.append(num)
    else:
        grupoB.append(num)

print(f'Grupo A: {grupoA}')
print(f'grupo B: {grupoB}')

if sum(grupoA) > sum(grupoB):
    print(f'Grupo A VENCEU com soma {sum(grupoA)}!')
elif sum(grupoB) > sum(grupoA):
    print(f'Grupo B VENCEU com soma {sum(grupoB)}!')
else:
    print(f'EMPATE com soma {sum(grupoA)}!')'''
t1 = 0
t2 = 1
cont = 1

while cont <= 99:
    print(t1)
    t3 = t1 + t2
    t1 = t2
    t2 = t3
    cont += 1
