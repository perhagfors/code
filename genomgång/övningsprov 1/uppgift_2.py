varor = ["mjölk", "bröd", "smör", "ost", "äpplen", "kaffe"]
print(varor)
varor.append(input('Lägg till en vara: '))
små_bokstäver=[e.lower() for e in varor]
små_bokstäver.sort()
print(små_bokstäver)
ta_bort = input('Vilken vara vill du ta bort?: ')
ta_bort.lower()
if ta_bort in små_bokstäver:
    små_bokstäver.remove(ta_bort)
    print('Borttaget!')
else: print('Finns inte i listan.')
print(små_bokstäver)