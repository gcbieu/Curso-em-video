fator = 1
print('----FATORANDO----')

n = int(input('Digite um número: '))
c = n

print(f'Calculando {n}! = ', end='')
while c > 0:
    print(c, end='')
    print(' x ' if c > 1 else ' = ', end='')
    fator *= c
    c -= 1
print(fator)