while True:
    lösenord = input('Skriv in valfritt lösenord:')
    print(lösenord[1].isdigit())
    print(f'Lösenordet har {len(lösenord)} tecken, första tecknet är {lösenord[0]} och sista tecknet är {lösenord[-1]}.')
    sant = 0
    if len(lösenord)>=8:
        for e in lösenord:
            if e.isdigit():
                sant = True
    if sant:
        break
print(f' Lösenordet är godkänt.')