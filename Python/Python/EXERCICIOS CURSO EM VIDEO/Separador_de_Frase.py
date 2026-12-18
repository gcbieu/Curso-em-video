'''vogal = 'AEIOU'
num = '0123456789'
vogais = []
consoantes = []
nums = []


frase = str(input('Digite uma frase: ')).strip().upper().replace(' ', '')

for c in frase:
    if c in vogal:
      vogais.append(c)
    elif c in num:
        nums.append(c)
    else :
        consoantes.append(c)

print(vogais)
print(consoantes)
print(nums)'''

vogais = 'AEIOU'
newfrase = []

frase = str(input('Digite uma frase: ')).strip().upper()

for c in frase:
    if c not in vogais:
        newfrase.append(c)
print(''.join(newfrase[::-1]))