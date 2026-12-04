with open("input.txt", "r", encoding="utf-8") as fil:
    # Konverterar varje rad till ett heltal (använd float för decimaltal)
    tal = [int(rad.strip()) for rad in fil if rad.strip()]

print(sum(tal))  # Nu går det att räkna med listan