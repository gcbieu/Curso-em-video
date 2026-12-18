from collections import defaultdict
alfabeto = defaultdict(int)

frase = str(input('Digite uma frase: ')).strip().replace(' ','').upper()

for c in frase:
    if 'A' <= c <= 'Z':
        alfabeto[c] += 1

letras_mais = max(alfabeto, key=alfabeto.get)
print(f'A letra que mais se aparece é "{letras_mais}" , com {alfabeto[letras_mais]} ocorrências.')