nums = [4, 2, 7, 2, 9, 4, 1, 7, 5]
newnums = []

for c in nums:
    if c not in newnums:
        newnums.append(c)

print(newnums)