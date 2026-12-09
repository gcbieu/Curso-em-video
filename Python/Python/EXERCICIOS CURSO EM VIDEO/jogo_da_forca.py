import random
vida = 6
escolha = ""

print(f'-=-'*20)
print(f'Jogo da Forca')

while escolha != "1" and escolha != "2":
     print('Você quer jogar de 1 ou de 2?\n')
     escolha = input('Digite 1 ou 2: ')
     if escolha == "1":

        lista = ["BANANA", "MORANGO", "UVA", "MELANCIA"]
        palavra = random.choice(lista)
        
        print(f'-=-'*20)
        print(f'Jogo da Forca')

        print(f'\n{'-' * len(palavra)}')
        print(f'Dica: Tem {len(palavra)} letras\n')

        result = ["_"] * len(palavra)

        while vida > 1 and "_" in result:
            resp = input('Digite uma letra: ').strip().upper()

            if palavra.find(resp) != -1:
                    posicao = palavra.find(resp)
                    result[posicao] = resp
                    print(f'\033[30;42m ACERTOU! \033[m {"".join(result)}')
            else:
                print(f'\033[0;30;41m ERROU! \033[m tente novamente ')
                vida = vida - 1 
                print(f'Vida: {vida}')
     else:
        palavra = input('\nDigite uma palavra: ').strip().upper().replace(' ', '')

        print("\n" * 50)

        print(f'-=-'*20)
        print(f'Jogo da Forca')

        print(f'\n{'-' * len(palavra)}')
        print(f'Dica: Tem {len(palavra)} letras\n')

        result = ["_"] * len(palavra)

        while vida > 1 and "_" in result:
            resp = input('Digite uma letra: ').strip().upper()

            if palavra.find(resp) != -1:
                    posicao = palavra.find(resp)
                    result[posicao] = resp
                    print(f'\033[30;42m ACERTOU! \033[m {"".join(result)}')
            else:
                print(f'\033[0;30;41m ERROU! \033[m tente novamente ')
                vida = vida - 1 
                print(f'Vida: {vida}')

print('\nFIM')
print('-=-'*20)