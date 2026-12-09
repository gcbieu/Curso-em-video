print('----Conversor de medidas----')

mt = float(input('Digite o valor em metros: '))
cm = mt*100
mm = mt*1000

print('A media de {}m corresponde a {:.0f}cm e {:.0f}mm'.format(mt, cm, mm))
