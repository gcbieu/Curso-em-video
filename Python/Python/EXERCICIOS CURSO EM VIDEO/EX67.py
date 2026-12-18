while True:
    print('==' * 10)
    n = int(input('Quer ver a tabuada de qual valor? '))
    print('==' * 10)
    if n > 0:
        for c in range (1, 11):
            print(f'{n} x {c} = {n*c} ')
    else:
        break

print('PROGRAMA TABUADA ENCERRADO')
