"""
ANSI
escape sequence
\033[style;text;back m]
\033[0;33;44 m]

style : 0(None), 1(bold), 4(underline), 7(negative)
text: 30(branco), 31(vermelho), 32(verde), 33(amarelo), 34(azul), 35(magena), 36(ciano), 37(cinza)
back: 40, 41, 42, 43, 44, 45, 46, 47

print(f'\033[0;30;41m')
print(f'\033[4;33;44m')
print(f'\033[1;35;43m')
print(f'\033[30;42m')
print(f'\033[m')
print(f'\033[7;30m')

"""