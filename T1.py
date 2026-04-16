l= float(input("qual a largura do cômodo?: "))
c= float(input("qual a comprimento do cômodo?: "))

a= c*l
if a < 2.5:
    print(f"O valor irá ser de 45.00 reais")
    print(f"A área é {a} metros quadrados")
    print(f"A quantidade de pisos que vai precisar é de 1 piso")
else:
    p= int(a/2.5)
    v= p*45
    print(f"O valor será de {v} reias")
    print(f"A quantidade de pisos que vai precisar é de {p}")
    print(f"A área é {a} metros quadrados")
