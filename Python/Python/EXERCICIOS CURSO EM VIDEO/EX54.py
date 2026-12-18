maior_idade = []
menor_idade = []


for c in range(7):
    ano = int(input(f'Em que ano a {c+1}º pessoa nasceu? ').strip())
    idade = 2026 - ano
    if  idade > 21:
        maior_idade.append(idade)
    else:
        menor_idade.append(idade)

print(f'\nQuantidade de pessaos maiores de idade: {len(maior_idade)}')
print(f'Quantidade de pessaos menores de idade: {len(menor_idade)}')