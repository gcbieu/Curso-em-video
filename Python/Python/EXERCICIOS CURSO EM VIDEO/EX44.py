preco = float(input('Digite o valor do produto: ').strip().replace(',','.'))
print('\n')
print('-=-'*20)
print('\nEscolha as condições de pagamento')
print(f'1 = Á vista: 10% de desconto')
print(f'2 = Á vista no cartão: 5% de desconto')
print(f'3 = Em até 2x no cartão')
print(f'4 = 3x ou mais no cartão: 20% de juros')
cond = int(input('Digite a forma de pagamento: ').strip())

if cond == 1:
    desc = preco * 0.10
    print(f'Valor do produto: R${preco:.2f} \nValor a pagar: R${preco-desc:.2f}')
elif cond == 2:
    desc = preco * 0.05
    print(f'Valor do produto: R${preco:.2f} \nValor a pagar: R${preco-desc:.2f}')
elif cond == 3:
    print(f'Valor a pagar: R${preco:.2f} \nValor das Parcelas: 2x de R${preco/2:.2f}')
else:
    valor = preco * 0.20
    print(f'Valor do produto: R${preco:.2f} \nValor a pagar: R${preco+valor:.2f}')