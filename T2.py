d= int(input('Qual a distância da viajem?: '))
mc= float(input(' Qual é a média de combustível que esse carro faz?: '))
l= d/mc
v= l*5.80

print(f'A quantidade de litros que será gasta nessa viajem é de {l} litros')
print(f' O valor gasto de combustível nessa viajem será de {v} reais')
