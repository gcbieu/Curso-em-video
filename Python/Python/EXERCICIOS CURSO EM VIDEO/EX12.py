print('----Calculando Descontos')

valor = float(input('Digite o valor do produto: R$'))
novo = valor * 5/100
print(f'\nVocê ganhou 5% de desconto\n')
print(f'Valor com desconto: R${valor-novo:.2f}')