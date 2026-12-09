print(f'\033[0;30;41m Olá mundo \033[m')
print(f'\033[4;33;44m Olá mundo \033[m')
print(f'\033[1;35;43m Olá mundo \033[m')
print(f'\033[30;42m Olá mundo \033[m')
print(f'\033[m Olá mundo \033[m')
print(f'\033[7;30m Olá mundo \033[m')

nome = input('Digite seu nome: ')
print(f'Olá {'\033[0;30;41m'}{nome}{'\033[m'}')