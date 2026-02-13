jelenlegi = int(input("Kérem a jelenlegi árat: "))
arcsokkentes = float(input("Mennyivel csökkentené? "))
atvalt = (jelenlegi/100)*arcsokkentes
full = jelenlegi - atvalt
print(f"Az alkatrész mostani ára: {jelenlegi}, az alkatrész új ára: {full}")

