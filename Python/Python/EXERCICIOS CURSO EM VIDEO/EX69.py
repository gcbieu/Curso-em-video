resp = 'S'
tot18 = 0
tothomem = 0
totmulher = 0
while True:
    print('-'*30)
    print('Cadastre uma pessoa')
    print('-' * 30)
    idade = int(input("Idade: "))
    sexo = str(input("Sexo [M/F]: ")).upper().strip()
    print('-' * 30)
    if idade > 18:
        tot18 += 1
    if sexo == 'M':
        tothomem += 1
    if sexo == 'F' and idade < 20:
        totmulher += 1

    resp = input('Quer continuar? [S/N]: ').strip().upper()
    if resp != 'S':
        break

print(f'Quantas pessoas tem mais de 18 anos?: {tot18}')
print(f'Quantos homens foram cadastrados?: {tothomem}')
print(f'Quantas mulheres tem menos de 20 anos?: {totmulher}')