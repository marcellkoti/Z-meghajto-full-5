import random
jegyek = []
kuljegy = 0
jegydb = int(input("Hány jegyet kapott"))
for i in range(0,jegydb):
    szam = random.randint(1,5)
    jegyek.append(szam)
    kuljegy += szam

atlag = round(kuljegy/len(jegyek))

print(f"A jegyek: {jegyek}")
print(f"A jegyek átlaga: {atlag}")

if atlag >= 4.0:
    print("A hallgató ösztöndíjra jogosult")
else:
    print("A hallgató nem jogosult ösztöndíjra")










