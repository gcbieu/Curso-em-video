sexo = 0
while sexo != 'M' and sexo != 'F':
    sexo = str(input('Informe seu sexo [M/F]: ')).strip().upper()
    if sexo != 'M' and sexo != 'F':
        print('Digite apenas M ou F')
print(sexo)