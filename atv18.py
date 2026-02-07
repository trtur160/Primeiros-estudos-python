d = int(input('digite a distancia da sua viagem'))
if d <= 200:
    pv = d * 0.50
    print(f'a viagem custara {pv:.2f} por km')
else:
    pv = d * 0.45
    print(f'a viagem custara {pv:.2f} com o desconto de acordo com a distancia')