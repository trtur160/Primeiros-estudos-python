from math import sqrt
ca1 = float(input('digite a primeria medida do cateto: '))
ca2 = float(input('digite a segunda medida do cateto: '))
hi = (sqrt(ca1+2) + sqrt(ca2+2))

print(f'o valor da hipotenusa é igual a {hi:.2f}')