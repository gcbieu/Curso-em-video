n = s = 0
nums = []
while True:
    n = int(input('Digite um valor (999 para parar): '))
    if n == 999:
        break
    nums.append(n)
    s+=1

print(f'A soma dos {s} valores foi {sum(nums)}!')