frase = input('Digite uma frase: ').upper()
vogais = 'AEIOU'

encontrar = [c for c in frase if c in vogais]
print(encontrar)
print(f'Total de {len(encontrar)} vogais')
print(f'A aparece: {frase.count("A")}')
print(f'E aparece: {frase.count("E")}')
print(f'I aparece: {frase.count("I")}')
print(f'O aparece: {frase.count("O")}')
print(f'U aparece: {frase.count("U")}')
print(f'Frase ao contrario: {frase[::-1]}')
if frase.replace(' ','') == frase[::-1].replace(' ',''):
    print('É um palindromo')
else:
    print('Não é um palindromo')