import random

num2 = -1
tentativas = []
computador = random.randint(0, 10)

print('-=-'*20)
print('Acabei de pensar em um número entre 0 e 10. Tente adivinhar')
print('-=-'*20)

while num2 != computador:

        num2 = int(input('\nDigite um número: ').strip())

        if num2 < computador:
            print(f'Mais...  Tente mais uma vez')
        elif num2 > computador:
            print('Menos... Tente mais uma vez')
        tentativas.append(num2)

print('\nAcertou!')
print(f'O número era: {computador}')
print(f'Quantidade de tentativas: {len(tentativas)}')