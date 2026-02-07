v = int(input('digite a velocidade do veiculo: '))
print(f'a velocidade é de {v}Km por hora')
if v <= 80:
    print('parabéns !!! esta é a velocidade adequada')
else:
    va = v - 80
    vm = va * 7
    print(f'velocidade de {va}Km a mais do que permidido multa aplicada, tera que pagar 7 reias por km acima do limite')
    print(f'o valor da multa é R${vm:.2f}')