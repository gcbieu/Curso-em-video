num = int(input('Digite um número inteiro: ').strip())

conversao = int(input('Digite 1 para conversão binária, 2 para octal e 3 para hexadecimal: ').strip())

if conversao == 1:
    print(f'Conversão para número binário {bin(num)}')

elif conversao == 2:
    print(f'Conversão para número octal: {oct(num)}')
else:
    print(f'Conversão para número hexadecimal {hex(num)}')