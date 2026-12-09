retas = []
print('-=-'*20)
print('Analisador de Triângulo')
print('-=-'*20)

for i in range (3):
    reta = float(input(f'Digite o comprimento da {i+1}º reta: '))
    retas.append(reta)

if retas[0] + retas[1] > retas[2] and retas[0] + retas[2] > retas[1] and retas[1] + retas[2] > retas[0]:
    print('Os segmentos acima podem formar um triângulo!')
else:
    print('Os segmentos acima  não pode formar um triângulo!')