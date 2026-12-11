#a)
mening = input('Skriv in en mening: ')
uppdelad_mening = mening.split()
antal_ord = len(uppdelad_mening)
print(f' Meningen består av {antal_ord} ord')
#b)
akronym = ''
for ord in uppdelad_mening:
    akronym+= ord[0].upper()
print(f'Akronym: {akronym}')
#c)
censurerad_mening = []
for ord in uppdelad_mening:
    if len(ord) > 2:
        censurerad_mening.append(ord[0] + '_'*(len(ord)-2) + ord[len(ord)-1])
    else: censurerad_mening.append(ord)
utskrift = ' '.join(censurerad_mening)
print(utskrift)
