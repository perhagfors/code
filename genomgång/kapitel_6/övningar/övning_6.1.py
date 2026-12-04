talen = input('Skriv in ett antal tal:')
lista = talen.split()
tal_lista =[int(e) for e in lista]
utan_dubblet=[]
for e in tal_lista:
        if e not in utan_dubblet:
                utan_dubblet.append(e)
for e in utan_dubblet:
        print(f'{e:3}', end='')