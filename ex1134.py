
contAlcool = 0
contGasolina = 0
contDiesel = 0

while True:
    print('''
        Escolha o combustivel:
          
        [1] - Alcool
        [2] - Gasolina
        [3] - Diesel
        [4] - Fim
          
          ''')
    
    opcao = int(input())
    if opcao == 1: 
        print('Alcool')
        contAlcool += 1
    elif opcao == 2:
        print('Gasolina')
        contGasolina += 1
    elif opcao == 3:
        print('Diesel')
        contDiesel += 1
    elif opcao == 4:
        break
    else:
        print('Opcao Invalida')

print(f'Alcool: {contAlcool}')
print(f'Gasolina: {contGasolina}')
print(f'Diesel: {contDiesel}')