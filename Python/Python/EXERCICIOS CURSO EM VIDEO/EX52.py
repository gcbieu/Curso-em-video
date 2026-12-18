num_primo = []

num = int(input('Digite um número inteiro: ').strip())

for c in range (1, num + 1):
    if num % c == 0:
        num_primo.append(c)

if len(num_primo) == 2:
    print(f'{num} é um número primo')
else:
    print(f'{num} Não número primo')