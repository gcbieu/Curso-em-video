import math

angulo = float(input('Digite o angulo: '))

seno = math.sin(math.radians(angulo))
cosseno = math.cos(math.radians(angulo))
tangente = math.tan(math.radians(angulo))

print('\n----Seno, Cosseno e Tangete----')
print(f'Seno = {seno:.2f}')
print(f'Cosseno = {cosseno:.2f}')
print(f'Tangente = {tangente:.2f}')