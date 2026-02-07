a = int(input('digite um ano '))

if (a % 4 == 0 and a % 100 != 0) or (a % 400 == 0):
    print('ano bisexto')
else:
    print('ano comum')