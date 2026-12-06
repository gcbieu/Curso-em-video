print('---Conversor de Moedas----')

real=float(input('Quanto você quer converter? \n'))
dolar = real/5.71
print('Com R${:.2f} você pode comprar  Us${:.2f}'.format(real, dolar))