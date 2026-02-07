n1 = int(input('digite o primeiro número'))
n2 = int(input('digite o segundo número'))
n3 = int(input(' digite o terceiro número'))

maior = n1
if n2 > maior:
    maior = n2
elif n3 > maior:
    maior = n3
menor = n1
if n2 < menor:
    menor = n2
elif n3 < menor:
    menor = n3

print(f'o maior número é o {maior}')
print(f'o menor número é {menor}')