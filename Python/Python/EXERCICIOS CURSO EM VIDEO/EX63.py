print('---FIBONACCI---')
n = int(input('Digite um número: '))

t1 = 0
t2 = 1
cont = 1

while cont <= n:
    print(t1, end=' -> ')
    t3 = t1 + t2
    t1 = t2
    t2 = t3
    cont += 1
print('FIM')