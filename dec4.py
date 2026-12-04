"""
BEVEZETŐ PÉLDA: Egymásba ágyazott (beágyazott) while ciklus

Gondoljunk egy órára! A PERCMUTATÓNAK körbe kell érnie, mielőtt az ÓRAMUTATÓ egyet lép.
A beágyazott ciklus pontosan így működik:
  - a KÜLSŐ ciklus az óramutató (lassú),
  - a BELSŐ ciklus a percmutató (gyors) – a külső ciklus minden egyes lépésénél végigfut.
"""

ora = 1
while ora <= 3:                 # KÜLSŐ ciklus: 3-szor fut le
    print("Óra:", ora)

    perc = 1                    # A belső számlálót minden órában újra 1-re állítjuk!
    while perc <= 4:            # BELSŐ ciklus: óránként 4-szer fut le
        print("   perc:", perc)
        perc += 1               # Léptetjük a percmutatót.

    ora += 1                    # Léptetjük az óramutatót.

print("Kész!")

# A belső print összesen 3 * 4 = 12-szer fut le.
#
# Két gyakori hiba:
#   1) Ha a "perc = 1" sort a külső ciklus ELÉ tesszük, a belső ciklus csak az első órában fut le,
#      utána a perc értéke már 5 marad.
#   2) Ha kifelejtjük a "perc += 1" vagy az "ora += 1" sort, végtelen ciklust kapunk.

# Próbáld ki: szorzótábla. A külső ciklus a SOROKAT, a belső az OSZLOPOKAT készíti.
print()
sor = 1
while sor <= 5:
    oszlop = 1
    while oszlop <= 5:
        print(sor * oszlop, end="\t")   # end="\t": tabulátor, nem lesz sortörés
        oszlop += 1
    print()                             # Minden sor végén sortörés.
    sor += 1

# Egy üres sort írunk ki, hogy a kimenet ne közvetlenül a parancssor alatt kezdődjön.
print()

"""
A Sugar! Shopban kapható Fudgy Chocolate Cake torták elmúlt négy heti eladásait egy listában tároljuk!
A naponta eladott torták számát most reprezentálja egy 0 és 9 közötti véletlenszám!
"""

"""
1. Feladat:
Hozzunk létre a megfelelő méretű listát és töltsük fel adatokkal!
"""

# A "random" modul véletlenszámok előállítására szolgál.
# Az "import" paranccsal tesszük elérhetővé a programunk számára.
import random

# Létrehozunk egy üres listát. Ebbe kerülnek majd a napi eladások.
eladasok = []

# 4 hét = 4 * 7 = 28 nap, ezért 28 számot kell a listába tennünk.
# Az "i" egy számláló változó: azt mutatja, hányadik napnál tartunk.
i = 1
while i <= 28:                              # Addig ismétlünk, amíg i el nem éri a 28-at.
    eladasok.append(random.randint(0, 9))   # randint(0, 9): véletlen egész szám 0 és 9 között (a 9 is benne van).
                                            # append(): a lista végére fűzi az új elemet.
    i += 1                                  # Növeljük a számlálót eggyel (ugyanaz, mint: i = i + 1).
print(eladasok)                             # Kiírjuk a teljes listát egyben.

# FIGYELEM: zárójel nélkül ez a sor NEM csinál semmit!
# Az eladasok.clear() (zárójellel) kiürítené a listát – de itt erre nincs is szükség,
# hiszen a további feladatokhoz kellenek az adatok.
eladasok.clear

"""
Ugyanez rövidebben, "for" ciklussal (csak megjegyzésként, nem fut le):
A range(28) a 0, 1, 2, ..., 27 számokat adja, tehát a ciklus pontosan 28-szor fut.
A "_" azt jelzi, hogy a ciklusváltozó értékére nincs szükségünk.

for _ in range(28):
    eladasok.append(random.randint(0,9))
print(eladasok)
"""
"""
2. feladat:
A példában látható módon írjuk ki a képenyőre a lista taralmát
PÉLDA:
1. nap: 7 db
2. nap: 4 db
...
28. nap: 2 db
"""

# A lista elemeit sorszámmal (indexszel) érjük el. Az indexelés 0-tól kezdődik!
# Vagyis eladasok[0] az 1. nap, eladasok[1] a 2. nap, ... eladasok[27] a 28. nap.
i = 0
while i < len(eladasok):                        # len(): a lista hossza (itt 28).
    # Az f"..." (f-string) segítségével a {} közé írt kifejezések értéke a szövegbe kerül.
    # Azért írunk i + 1-et, mert az emberek 1-től számolják a napokat, a Python 0-tól.
    print(f"{i + 1}. nap: {eladasok[i]} db")
    i += 1
"""
3. feladat:
A példában látható módon írjuk ki a képernyőre a lista tartalmát!
PÉLDA:
1. hét:
Hétfő: 7 db
Kedd: 4 db
...
Vasárnap: 2 db

2. hét:
Hétfő: 0 db
Kedd: 3 db
...
Vasárnap: 8 db
...
4. hét:
Hétfő: 6 db
Kedd: 7 db
...
Vasárnap: 8 db
"""
# A napok neveit egy "tuple"-ben (rendezett n-esben) tároljuk.
# Olyan, mint a lista, csak utólag nem lehet módosítani – a napok neve úgysem változik.
napok = ("Hétfő", "Kedd", "Szerda", "Csütörtök", "Péntek", "Szombat", "Vasárnap")

# Egymásba ágyazott (beágyazott) ciklust használunk:
#   - a külső ciklus (i) a heteken megy végig: 0, 1, 2, 3
#   - a belső ciklus (j) az adott hét napjain: 0, 1, ..., 6
i = 0
while i < len(eladasok) / 7:                    # 28 / 7 = 4 hét
    j = 0                                       # Minden új hétnél újra a hétfőtől (0) kezdünk.
    print(f"\n{i + 1}. hét:")                   # A "\n" egy sortörés, így üres sor lesz a hetek között.
    while j < 7:
        # Melyik listaelem tartozik az i. hét j. napjához?
        # Minden hét 7 napot "ugrik": i * 7, majd ehhez adjuk a hét napját: + j.
        # Pl. 2. hét (i=1) szerdája (j=2): 1 * 7 + 2 = 9. index.
        print(f"{napok[j]}: {eladasok[i * 7 + j]} db")
        j += 1
    i += 1

"""
4. feladat:
A példában látható módon írjuk ki a képernyőre, hogy hetente és a teljes vizsgált
időszakban mennyi tortát adott el cukrázda:
1. hét: 34 db
2. hét: 26 db
3. hét: 53 db
4. hét: 37 db
Összesen: 150 db
"""
# Összegzés programozási tétele: egy változót 0-ról indítunk, és sorban hozzáadjuk az elemeket.
print()
i = 0
teljesosszeg = 0                                # A 4 hét összes eladása – ezt csak egyszer nullázzuk.
while i < len(eladasok) / 7:
    hetiosszeg = 0                              # Minden hét elején újra 0-ról indulunk!
    j = 0
    while j < 7:
        hetiosszeg += eladasok[i * 7 + j]       # Hozzáadjuk az adott napi eladást a heti összeghez.
        j += 1
    print(f"{i + 1}. hét: {hetiosszeg} db")
    teljesosszeg += hetiosszeg                  # A hét végén a heti összeget a teljes összeghez adjuk.
    i += 1
print(f"Összesen: {teljesosszeg} db")

"""
5. feladat (HF):
A pédában látható módon készítsünk grafikont a listában tárolt időszak eladásaiból!
PÉLDA:
1. nap: ###
2. nap: ######
3. nap:
4. nap: ##########
...
28. nap: ##
"""

# Minden naphoz annyi "#" jelet írunk ki, ahány tortát aznap eladtak.
print()
i = 0
while i < len(eladasok):
    # Az end="" azt jelenti, hogy a print után NE legyen sortörés,
    # így a "#" jelek ugyanabba a sorba kerülnek.
    print(f"{i + 1}. nap:", end="")
    j = 0
    while j < eladasok[i]:                      # Pontosan eladasok[i] darab "#" jelet írunk.
        print("#", end="")
        j += 1
    print()                                     # A nap sorának végén most már jöhet a sortörés.
    i += 1

"""
6. feladat:
A példában látható módon írjuk ki a képenyőre, hogy szerepel-e olyan nap a
vizsgált időszakban, amikor az eladott torták száma osztható 3-mal.
PÉLDA:
Volt ilyen nap a vizsgált időszakban. (17.nap).
vagy
Nem volt ilyen nap a vizsgált időszakban
"""

# Lineáris keresés programozási tétele:
# Az elejétől kezdve egyesével megnézzük az elemeket, amíg meg nem találjuk,
# amit keresünk, VAGY el nem érjük a lista végét.

# A % a maradékos osztás jele. Ha x % 3 == 0, akkor x osztható 3-mal.
# (Megjegyzés: a 0 is osztható 3-mal, hiszen 0 % 3 == 0.)
i = 0
# A ciklus addig lép tovább, amíg (1) van még elem, ÉS (2) az aktuális elem NEM osztható 3-mal.
# A sorrend fontos: először ellenőrizzük, hogy i érvényes index-e, csak utána nézzük az elemet.
while i < len(eladasok) and eladasok[i] % 3 != 0:
    i += 1

# Ha a ciklus azelőtt állt meg, hogy a lista végére értünk volna, akkor találtunk ilyen napot.
if i < len(eladasok):
    print(f"\nVolt ilyen nap a vizsgált időszakban. ({i + 1}.nap).")
else:
    print("\nNem volt ilyen nap a vizsgált időszakban")

# Ugyanez a keresés másképp: "break" utasítással.
# A break azonnal kilép a ciklusból, amint megtaláltuk a keresett elemet.
i = 0
while i < len(eladasok):
    if eladasok[i] % 3 == 0:
        break                                   # Megvan! Kilépünk, és i megőrzi a talált indexet.
    i += 1

# Ez a rész még nincs befejezve: jelenleg csak egy üres sort ír ki.
if i < len(eladasok):
    print(f"")

"""
7. feladat:
A példában látható módon írjuk ki a képernyőre, hogy igaz-e az az állítás hogy
a vizsgált időszakban volt olyan egymást követő három nap, amikor ugyanannyi
tortát adott el a cukrázda.
PÉLDA:
Igaz az állítás
Eladott torták száma: 7 db
Napok: 14., 15., 16.
vagy
nem igaz az állítás
"""

# Mindig az i., (i+1). és (i+2). napot hasonlítjuk össze.
# Azért megyünk csak len(eladasok) - 2-ig, mert különben az i + 2 kilógna a listából
# (IndexError hibát kapnánk).
i = 0
while i < len(eladasok) - 2:
    # Hosszabb írásmód:
    # if eladasok [i] == eladasok [i + 1] and eladasok [i] == eladasok[i + 2]:
    # Pythonban az összehasonlítások láncolhatók, ez ugyanazt jelenti:
    if eladasok[i] == eladasok[i + 1] == eladasok[i + 2]:
        break                                   # Találtunk három egyforma, egymást követő napot.
    i += 1

if i < len(eladasok) - 2:
    print(f"\nIgaz az állítás")
    print(f"Eladott torták száma: {eladasok[i]} db")
    print(f"Napok: {i + 1}, {i + 2}, {i + 3}")
# Megjegyzés: itt hiányzik az "else" ág, ami kiírná, hogy "Nem igaz az állítás".

"""
8. feladat (HF):
Igaz-e az az állítás, hogy volt olyan hét, amikor az adott héten eladott torták
mennyisége meghaladta a 40-et?
PÉLDA:
Igaz az állítás.
Hét sorszáma: 3
A 3. héten eldott torták mennyisége: 47 db
vagy
Nem igaz az állítás
"""

# Ötlet: hetente összeadjuk az eladásokat, és ha valamelyik heti összeg 40 fölött van, megállunk.
#
# FIGYELEM – ebben a megoldásban hibák vannak:
#      A "j = 0" és a "hetitorta = 0" a külső ciklus ELŐTT van, nem azon BELÜL.
#      Így az első hét után j már 7, ezért a belső ciklus a többi héten le sem fut,
#      a hetitorta pedig nem nullázódik hétről hétre.
#      Helyesen mindkettőt a külső ciklus elején kellene nullázni (mint a 4. feladatban).
#  
# 
i = 0
j = 0
hetitorta = 0
while i < len(eladasok) / 7:                    # Külső ciklus: hetek
    while j < len(eladasok) / 4:                # Belső ciklus: a hét napjai
        hetitorta += eladasok[j + i * 7]
        if hetitorta > 40:
            break                               # Kilépünk a belső ciklusból...
        j += 1
    if hetitorta > 40:
        break                                   # ...majd a külső ciklusból is.
    i += 1

if i < len(eladasok) / 7:
    print(f"Igaz az állítás.")
    print(f"A hét sorszáma: {i + 1}")
    print(f"A {i + 1}. héten eladott torták mennyisége: {hetitorta} db")
else:
    print("Nem igaz az állítás")


"""
9. feladat:
A példában látható módon írjuk ki a képernyőre, hogy hányadik napon adta el a
cukrázda a legtöbb tortát!
PÉLDA:
Legtöbb eladott torta: 8 db
Nap sorszáma: 27.
"""

# Szélsőérték (maximum vagy minimum) keresés programozási tétele:
# Feltételezzük, hogy az ELSŐ elem a legnagyobb, majd végigmegyünk a többin.
# Ha találunk nagyobbat, azt jegyezzük meg új maximumként.

maxErtek = eladasok[0]      # Az eddig talált legnagyobb érték.
maxHely = 0                 # Az eddig talált legnagyobb érték helye (indexe).
i = 1                       # 1-től indulunk, mert a 0. elemet már "megnéztük".
while i < len(eladasok):
    if eladasok[i] > maxErtek:      # Nagyobbat találtunk?
        maxErtek = eladasok[i]      # Akkor ez az új maximum...
        maxHely = i                 # ...és megjegyezzük, hol volt.
    i += 1

# Mivel ">" (és nem ">=") jelet használunk, egyenlőség esetén az ELSŐ előfordulás marad meg.
print(f"\nLegtöbb eladott torta: {maxErtek} db")
print(f"Nap sorszáma: {maxHely + 1}.")


"""
10. feladat:
A példában látható módon írjuk ki a képernyőre, hogy hányadik napon adta el a
cukrázda a legkevesebb tortát és ez az érték hányszor fordul elő a vizsgált időszakban!
PÉLDA:
Legkevesebb eladott torta: 1 db
Előfordulások száma: 4 db
Előfordulások helye(i): 4. 6. 13. 24.
"""

# 1. lépés: minimumkeresés – ugyanúgy működik, mint a maximumkeresés, csak "<" jellel.
minertek = eladasok[0]
minhely = 0
i = 1
while i < len(eladasok):
    if eladasok[i] < minertek:
        minertek = eladasok[i]
        minhely = i
    i += 1

print(f"\nKevesebb eladott torta: {minertek} db")
print(f"Nap sorszáma: {minhely + 1}.")

# 2. lépés: kiválogatás programozási tétele.
# Egy új listába ("helyek") összegyűjtjük az összes olyan napot (indexet),
# amikor pontosan a minimális mennyiséget adták el.
helyek = []
i = 0
while i < len(eladasok):
    if eladasok[i] == minertek:
        helyek.append(i)            # Az indexet tároljuk, nem az értéket!
    i += 1


print(f"\nLegkevesebb eladott torta: {minertek} db")
print(f"Előfordulások száma: {len(helyek)}")     # A "helyek" lista hossza = hányszor fordult elő.
print(f"Előfordulások helye: ", end="")

# "for" ciklussal végigmegyünk a "helyek" lista elemein; az "e" sorban felveszi mindegyik értékét.
# Itt is +1-et adunk, hogy 0-tól számolt index helyett 1-től számolt napot írjunk ki.
for e in helyek:
    print(f"{e + 1}. ", end="")
print()                             # A végén egy sortörés.

"""
9feledat
a peldaban lathato modon irjuk ki a keperbyőre hogya hányadik napon adta el a cukrász 
a legtobb és a legkevesebb tortát
példa:
legtobb eladott torta :8
legkevesebb eladot torta :27 
8

igaz e az az allitas hogy volt e olyan het amikor az adott heten eladott torták mennyisége meghalatta a 40- et
pl
igaz az allitas 
het sorszama 3
A(z) 3. héten eladott tortak mennyisege :47 db
vagy 
nem igaz
"""