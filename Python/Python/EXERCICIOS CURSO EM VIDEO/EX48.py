impares = []

for c in range (1, 501):
    if c % 2 !=0 and c % 3 == 0:
        impares.append(c)

print(sum(impares))