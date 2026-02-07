frase = 'Artur Henrique'
maiusculo = frase.upper()
minusculo = frase.lower()
print(f'{frase}, {maiusculo}, {minusculo}')
tamanho = len(frase)
print(f'quantidade de letras é de todo nome é {tamanho} letras')
primeiro_nome = frase.split()[0]
quantidade = len(primeiro_nome)
print(f'a quantidade de letras no primeiro nome é de {quantidade} letras')