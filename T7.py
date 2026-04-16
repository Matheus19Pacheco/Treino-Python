tt= int(input('Quanto tempo em horas você ficou estacionado(a)?: '))

if tt<=2:
    vt= tt*5
    print(f' Você irá pagar {vt} reais')

else:
    vt= ((tt-2)* 4) + 10
    print(f' Você irá pagar {vt} reais')
    
