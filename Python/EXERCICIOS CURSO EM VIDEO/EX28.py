import random
num = random.randint(0, 5)
num2 = int(input('Digite um número: ').strip())


if num2 == num:
    print('Acertou!')
else:
    print('Errou!')

print(f'O número era: {num}')