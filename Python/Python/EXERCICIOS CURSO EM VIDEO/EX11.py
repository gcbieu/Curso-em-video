print('----Pintando Parede----')

larg = float(input('Digite a largura da parede: '))
alt = float(input('Digite a altura da parede: '))

print('Sua parede tem dimensão de {}x{} e sua área é de {}m2.'.format(larg,alt, larg*alt))
print(f'Para pintar essa parede, será necessário {(larg*alt)/2}l de tinta')