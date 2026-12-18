num = 0
nums = []

while num != 999:
    num = int(input('Digite um número [999 para parar]: '))
    if num != 999:
        nums.append(num)

print(nums)
print(f'Quantidade de números digitados: {len(nums)}')
print(f'Soma dos números digitados: {sum(nums)}')

print('\nFIM')