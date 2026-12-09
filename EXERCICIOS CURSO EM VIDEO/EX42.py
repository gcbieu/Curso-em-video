retas = []
print('-=-'*20)
print('Analisador de Triângulo')
print('-=-'*20)

for i in range (3):
    reta = float(input(f'Digite o comprimento da {i+1}º reta: '))
    retas.append(reta)

if retas[0] + retas[1] > retas[2] and retas[0] + retas[2] > retas[1] and retas[1] + retas[2] > retas[0]:
    print('Os segmentos acima podem formar um triângulo!')
    if retas[0] == retas [1] and retas [2] == retas[0]:
        print(f'Triângulo equilátero, todos os lados iguais')
    elif retas[0] == retas [1] != retas[2] or retas[1] == retas [2] != retas[0] or retas[0] == retas [2] != retas[1]:
        print(f'Triângulo isósceles, dois lados iguais')
    else:
        print(f'Triângulo escaleno, todos os lados diferentes')
else:
    print('Os segmentos acima  não pode formar um triângulo!')