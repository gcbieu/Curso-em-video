print('=='*15)
print(' 10 TERMOS DE UMA PA')
print('=='*15)

a = int(input('Digite o primeiro termo: '))
r = int(input('Digite a razao: '))

for c in range(a, a + 10 * r, r):
    print(c)