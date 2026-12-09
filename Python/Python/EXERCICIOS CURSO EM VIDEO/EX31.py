km = float(input('Qual a distancia da sua viagem? '))

if km <= 200:
    print(f'Sua passagem vai custar R${km * 0.50:.2f}')
else:
    print(f'Sua passagem vai custar R${km * 0.45:.2f}')