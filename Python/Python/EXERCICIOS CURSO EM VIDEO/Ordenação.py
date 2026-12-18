import random
num = []
temp = 0
for i in range(100):
    num.append(random.randint(1, 100))

for passada in range(99):
    for c in range(99):
        if num[c] > num[c+1]:
            temp = num[c]
            num[c] = num[c+1]
            num[c+1] = temp
print(num)