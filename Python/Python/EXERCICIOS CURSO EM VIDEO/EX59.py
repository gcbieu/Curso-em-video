resp = []

n1 = float(input('\nDigite o primeiro valor: '))
n2 = float(input('Digite o segundo valor: '))

while resp != 5:
        print('\n[1] Somar')
        print('[2] Multiplicar')
        print('[3] Maior')
        print('[4] Novos números')
        print('[5] Sair do programa')

        resp = int(input('\n>>>>Qual a sua opção? '))

        if resp != 5:

            soma = n1 + n2
            mult = n1 * n2
            maior = max(n1, n2)

            if resp == 1:
                print(soma)
                print('\n')
            elif resp == 2:
                print(mult)
                print('\n')
            elif resp == 3:
                print(maior)
                print('\n')
            elif resp == 4:
                n1 = float(input('\nDigite o primeiro valor novo: '))
                n2 = float(input('Digite o segundo valor novo: '))
            else:
                print('Digite uma opcao valida!')

print('FIM DO PROGRAMA')