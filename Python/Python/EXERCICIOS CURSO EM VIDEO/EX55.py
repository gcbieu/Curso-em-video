pesos = []

for c in range (5):
    peso = float(input(f'Peso da {c+1}º pessoa: '))
    pesos.append(peso)

print(f'\nMaior peso: {max(pesos)}Kg')
print(f'Menor peso: {min(pesos)}Kg')
