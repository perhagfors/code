with open("input.txt", "r", encoding="utf-8") as fil:
    # Konverterar varje rad till ett heltal (använd float för decimaltal)
    tal = [int(rad.strip()) for rad in fil if rad.strip()]
högsta_värden = [[0,0],[0,0],[0,0]]
while len(tal) > 1:
    värde = tal[len(tal)-1]
    högsta = len(tal)-1
    antal = 0
    for j in range(högsta,0,-1):
            if tal[j] == värde:
                 antal +=1
                 del tal[j]
    if antal > högsta_värden[0][0]:
         högsta_värden[0][0]=antal
         högsta_värden[0][1]=värde
# Sorterar listan på plats: lägst antal (index 0) först
    högsta_värden.sort(key=lambda rad: rad[0])
print(högsta_värden[0][1]*högsta_värden[1][1]*högsta_värden[2][1])
