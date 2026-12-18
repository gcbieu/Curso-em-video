resp = 0
notas = []
while resp != -1:
    resp = int(input('Nota do aluno [-1 para sair]: '))
    nota = resp
    if resp != -1:
        notas.append(resp)

media = sum(notas) / len(notas)

print(notas)
print(f'QUANTIDADE DE ALUNOS: {len(notas)}')
print(f'MÉDIA DA TURMA: {media}')
print(f'Maior nota da turma: {max(notas)}')
print(f'Menor nota da turma: {min(notas)}')
print(f'Quantidade de alunos a cima da media: {len([nota for nota in notas if nota > media])}')

print('\nFIM DO PROGRAMA')