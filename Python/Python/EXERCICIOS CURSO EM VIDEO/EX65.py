resp = 'S'
num = 0
nums = []


while resp == 'S':
    num = int(input('Diga um valor: '))
    resp = str(input('Quer continuar? [S/N] ')).upper().replace('SIM', 'S')
    nums.append(num)

print(nums)
print(f'Média dos números: {sum(nums)/len(nums)}')
print(f'Maior valor digitado: {max(nums)}')
print(f'Menor valor digitado: {min(nums)}')

print('\nFIM')