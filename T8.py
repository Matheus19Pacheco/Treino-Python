pm= float(input('Qual é o peso da maça em kg?: '))

if pm <= 4:
    vm= pm*3
    print(f' O valor que irá pagar na maçã é de {vm} reais')

elif pm>4:
    vm= pm*2.7
    if vm>15:
        vd= vm%95
        print(f' O valor da maça é de {vd} reais')
    else:
        print(f' O valor que irá pagar na maçã é de {vm} reais')
