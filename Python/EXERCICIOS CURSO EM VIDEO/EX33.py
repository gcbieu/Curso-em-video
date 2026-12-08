nums = []

for i in range (3):
    num = int(input(f'Digite o {i+1}º número: '))
    nums.append(num)

if nums[0] > nums[1] and nums[0] > nums[2]:
    print(f'{nums[0]} é maior')
elif nums[1] > nums[0] and nums[1] > nums[2]:
    print(f'{nums[1]} é maior')
else:
    print(f'{nums[2]} é maior')

if nums[0] < nums[1] and nums[0] < nums[2]:
    print(f'{nums[0]} é menor')
elif nums[1] < nums[0] and nums[1] < nums[2]:
    print(f'{nums[1]} é menor')
else:
    print(f'{nums[2]} é menor')