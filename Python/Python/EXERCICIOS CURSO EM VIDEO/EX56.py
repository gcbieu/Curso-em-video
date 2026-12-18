nomes = []
idades = []
idades_f = []
idades_m = []
nomes_m = []
sexos = []


for c in range (4):

    print(f'\n----Dados da {c+1}º pessoa:----')
    nome = input('Nome:: ').strip().title()
    idade = int(input('Idade: ').strip())
    sexo = str(input('Sexo [M\F]: ').upper().replace('FEMININO', 'F').replace('MASCULINO', 'M'))

    nomes.append(nome)
    idades.append(idade)
    sexos.append(sexo)

    if sexo == 'F':
        if idade < 20:
            idades_f.append(idade)
    if sexo == 'M':
        idades_m.append(idade)
        nomes_m.append(nome)

maior_idade = max(idades_m)
posicao = idades_m.index(maior_idade)
nome_mais_velho = nomes_m[posicao]

print(f'\nMédia de idade do grupo: {sum(idades)/len(idades)} anos')
print(f'O homem mais velho tem {max(idades_m)} anos e se chama {nome_mais_velho}.')
print(f'Ao todo são {len(idades_f)} mulheres com menos de 20 anos')