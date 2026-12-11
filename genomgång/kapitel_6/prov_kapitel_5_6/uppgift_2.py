temperaturer =[]
while 'klar' not in temperaturer:
    värdet = input('mata in temperaturvärde:')
    if värdet.lower() == 'klar':
        break
    if värdet.isdigit():
        värdet = float(värdet)
        temperaturer.append(värdet)
if len(temperaturer) > 0:
    medel_temperatur = round(sum(temperaturer)/len(temperaturer),1)
    max_temperatur = max(temperaturer)
    min_temperatur = min(temperaturer)
else: 
    medel_temperatur = 'Listan saknar värden'
    max_temperatur = 'Listan saknar värden'
    min_temperatur = 'Listan saknar värden'
    


print(f'Medeltemperatur: {medel_temperatur}\n'
      f'Max temperatur: {max_temperatur}\n'
      f'Min temperatur: {min_temperatur}')
varma_dagar = []
for värde in temperaturer:
    if värde > 15:
        varma_dagar.append(värde)
print(f'Antal varma dagar: {len(varma_dagar)}. \n'
      f'{varma_dagar}')
