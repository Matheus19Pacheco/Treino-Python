c= int(input('Quantas camisetas você vai comprar: '))

if c <= 5:
    v= c*30
    print(f'Você pagará {v} reais')

elif c <10 and c>= 6:
    v= (c*30)
    vd= v -(v * 0.1) 
    print(f' Você pagará {vd} reais')

else:
    v= (c*30)
    vd= v -(v * 0.2) 
    print(f' Você pagará {vd} reais')
