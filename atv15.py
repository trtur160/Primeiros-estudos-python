import random 
n1 = int(input('digite um número de 1 a 5: '))
n = random.randint(1,5)
print(f'o número mostrado é {n}')
if n1 == n:
    print('venceu parabéns !!!')
else:
    print('perdeu :(')