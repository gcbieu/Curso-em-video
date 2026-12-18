palindromo = ''

frase = str(input('Digite uma frase: ').strip().replace(' ','').upper())
for c in range (len(frase) - 1, -1, -1):
        palindromo += frase[c]

if frase == palindromo:
    print('é um palindromo')
else:
    print('Não é um palindromo')