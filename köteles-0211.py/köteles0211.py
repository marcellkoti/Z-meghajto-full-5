#1.Feladat
szam = int(input("Kérek egy számot!: "))
szazasok = szam // 100
tizesek = szam // 10
egyesek = szam // 1
print(f"A {szam}-ban lévő \n százasok mennyisége: {szazasok} \n tizesek mennyisége: {tizesek} \n egyesek mennyisége: {egyesek}")

#2.Feladat
import math
szam2 = int(input("Kérek egy számot!: "))
for i in range(2,szam2):
    if szam2%i==0:
        print(i)
    















