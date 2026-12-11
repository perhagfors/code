förnamn = ''
efternamn = ''
while len(förnamn) < 3 or len(efternamn) < 3:
    förnamn=''
    efternamn=''
    förnamn += input('Skriv ditt förnamn: ')
    efternamn += input('Skriv ditt efternamn: ')
    if len(förnamn) < 3 or len(efternamn) < 3:
        print('Skriv in namnen på nytt.')
#a)
användarnamn = förnamn[0:3].lower()+efternamn[0:3].lower()
print(användarnamn)
vokaler = 'aeiouyåäö'
count = 0
#b)
for e in förnamn + efternamn:
    if e in vokaler:
        count+=1
print(f'Antal vokaler i namnet: {count}')