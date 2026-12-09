vel = float(input('Digite a velocidade do veiculo: '))

if vel > 80:
    multa = vel - 80
    print('Multado a multa custa R$7,00 por cada KM a cima do limite.')
    print(f'TOTAL: R${multa*7.00:.2f}')
else:
    print('Você está dentro do limite, boa viagem!')