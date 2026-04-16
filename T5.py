mo= float(input('Qual é o peso do morango em kg?: '))

if mo< 5:
    vm= mo * 2.50
    print(f' O valor do morango é {vm} reais')

elif mo>=5 and mo<=8:
    vm= mo*2.20
    print(f' O valor do morango é {vm} reais')

else:
    vm= (mo*2.20)
    vd= vm%10
    print(f' O valor do morango é {vm} reais')
