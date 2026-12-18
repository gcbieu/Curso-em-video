par = 0
impar = 0

for c in range(50):
    num = int(input(f'{c+1}º Digite um número: '))
    if num % 2 == 0:
        par += 1
    else:
        impar += 1

print(f'\nQuantidade de números pares: {par}')
print(f'Quantidade de números ímpares: {impar}')