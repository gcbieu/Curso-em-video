import random
computador = random.randint(0, 5)

print('-=-'*20)
print('Vou pensar em um número entre 0 a 5. Tente adivinhar')
print('-=-'*20)
num2 = int(input('\nDigite um número: ').strip())


if num2 == computador:
    print('Acertou!')
    print(f'O número era: {computador}')
else:
    print(f'Ganhei! Eu pensei no número {computador} e não no {num2}!')

