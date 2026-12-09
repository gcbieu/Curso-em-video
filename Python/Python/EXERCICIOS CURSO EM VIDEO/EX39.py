ano = int(input('Informe seu ano de nascimento: ').strip())
idade = 2026 - ano

if idade <= 17:
    print(f'Você ainda ira se alistar. {18-idade} ano para se alistar, aguarde!')
elif idade == 18:
    print('é hora de se alistar!')
else:
    print('Você passou do tempo de alistamento, procure a junta militar!')