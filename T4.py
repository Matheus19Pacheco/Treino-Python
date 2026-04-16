ht= int(input('Quantas horas você trabalhou esse mês?: '))
hp= 160
s= float(input('Quanto você rebebe?: '))

sh= s/160
        
if ht==hp:
         print(f' Você reberá {s} reais')

elif ht < hp:
    sd= sh*ht
    print(f' Você receberá {sd} reais')

else:
    hm= ht-hp
    st= ((hm*10) *1.5)+ s
    print(f' Você receberá {st} reais')
