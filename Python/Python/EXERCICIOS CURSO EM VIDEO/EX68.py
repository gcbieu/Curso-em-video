import random
vitoria = []

while True:
    resp = input('PAR OU ÍMPAR? [P/I]: ').upper().strip()[0]
    n = int(input('Digite um número de 1 a 10: '))

    computador = random.randint(1, 10)
    soma = computador + n

    if soma % 2 == 0:
        resultado = 'P'
    else:
        resultado = 'I'

    if resultado == resp:
        print('=='*10)
        print(f'Você jogou {n} e o computador jogou {computador}. Total de {soma}.')
        print('==' * 10)
        print(f'Você VENCEU!')
        print('Vamos jogar novamente!')
        print('-=' * 10)
        vitoria.append(n)
    else:
        break

print('==' * 10)
print(f'Você perdeu! computador jogou {computador}, Total de {soma}.')
print(f'Total de {len(vitoria)} vitórias')