valor_par = []

for c in range (6):
    num = int(input(f'Digite o {c+1}º valor: '))
    if num % 2 == 0:
        valor_par.append(num)
print(sum(valor_par))