print('Bem vindo a calduladora')
n1 = int(input('digite o segundo numero: '))
n2 = int(input('digite o segundo numero: '))

print('aqui estão as operação')
print(' "1" - multiplicação ')
print(' "2" - soma')
print(' "3" - subtração')
print(' "4" - divisão')

operação = input('Digite qual das operções voce deseja 1, 2 ou 3:  ')

if operação == "1":
    resultado = n1 * n2
    print(f'{n1} x {n2} = {resultado}5')
elif operação == "2":
    resultado = n1 + n2
    print(f'{n1} + {n2} = {resultado}')
elif operação == "3":
    resultado = n1 - n2 
    print(f"{n1} - {n2} = {resultado}")
elif operação == "4":
    resultado = n1 % n2 
    print(f"{n1} / {n2}")
else: 
    print("Algo deu errado!!!")