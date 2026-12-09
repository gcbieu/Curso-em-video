notas = []

for i in range (2):
    nota = float(input(f'Digite a {i+1}º nota: ').replace(',','.'))
    notas.append(nota)
    media = sum(notas) / 2

if media >= 7:
    print(f'Aprovado, média: {media}')
elif media >= 5:
    print(f'Recuperação, média: {media}')
else:
    print(f'Reprovado, média: {media}')