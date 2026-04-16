en= float(input(' Qual é o consumo de energia de sua casa por mês? '))

if en<= 100:
    vf= en * 0.5
    print(f' O valor a pagar é de {vf} reais')
    
else:
    vf= en * 0.75
    print(f' O valor a pagar é de {vf} reais')
