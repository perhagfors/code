#a)
poäng = [34, 48, 21, 50, 39, 15, 44]
max_poäng=max(poäng)
min_poäng=min(poäng)
total_poäng=sum(poäng)
medel_poäng=sum(poäng)/len(poäng)
print(f'maxpoäng: {max_poäng} minpoäng: {min_poäng} totalpäng: {total_poäng} medelpoäng: {medel_poäng:.2f}')
#b)
godkända=[e for e in poäng if e >= 35]
print(godkända)
godkända.sort()
print(godkända)