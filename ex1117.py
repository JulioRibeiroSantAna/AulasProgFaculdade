nota_valida = 0
nota = 0
media = 0

while nota_valida != 2:
    nota = float(input())
    if nota >= 0 and nota<=10:
        media += nota
        nota_valida += 1
    else:
        print('nota invalida')

media /= 2
print('media = {:.2f}'.format(media))