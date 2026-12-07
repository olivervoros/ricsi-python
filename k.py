"""
=====================================================================
  BEÁGYAZOTT CIKLUSOK + LISTÁK: GYAKORLÓ FELADATSOR
  Téma: Bence futónaplója (3 hét = 21 nap)
=====================================================================

Nehézség:  ⭐ könnyű   ⭐⭐ közepes   ⭐⭐⭐ nehéz

Minden feladatnál a "# TODO: ide írd a megoldást" sor alá dolgozz,
a "pass" sort pedig töröld ki, ha már van saját kódod.
A feladatokat while ciklussal oldd meg (ahol nem kérjük másképp)!
"""


# =====================================================================
# 0. RÉSZ: BEMELEGÍTÉS - BEÁGYAZOTT CIKLUS
# =====================================================================
"""
EMLÉKEZTETŐ
Gondolj egy mozi nézőterére! A jegyszedő SORONKÉNT halad végig:
  - a KÜLSŐ ciklus a sorokon lépked (A, B, C sor),
  - a BELSŐ ciklus az adott sor székein (1, 2, 3, 4. szék).
Amíg egy sor összes székét végig nem nézte, nem lép a következő sorra.
"""

sorok = ("A", "B", "C")
s = 0
while s < len(sorok):                   # KÜLSŐ ciklus: a sorok
    szek = 1                            # Minden új sornál újra az 1. széktől kezdünk!
    while szek <= 4:                    # BELSŐ ciklus: a székek
        print(f"{sorok[s]}{szek}", end=" ")
        szek += 1
    print()                             # A sor végén sortörés.
    s += 1
print()

# ⚠️ A belső ciklus számlálóját (szek = 1) a külső ciklus BELSEJÉBEN állítjuk vissza,
#    különben a második sortól kezdve a belső ciklus le sem fut.


"""
B1. feladat ⭐
Rajzolj ki egy 4 sorból és 6 oszlopból álló csillag-téglalapot
beágyazott while ciklussal!
PÉLDA:
******
******
******
******
"""
# TODO: ide írd a megoldást
sor = 1
while sor <= 4:
    oszlop = 1
    while oszlop <= 6:
        print("*", end="")
    print()


"""
B2. feladat ⭐⭐
Rajzolj ki egy 5 soros csillag-háromszöget beágyazott while ciklussal!
PÉLDA:
*
**
***
****
*****
💡 Tipp: a belső ciklus hányszor fusson le az 1. sorban? És a 3. sorban?
"""
# TODO: ide írd a megoldást
sor = 1
while sor <= 5:
    csillag = 1
    while csillag <= sor:
        print("*", end="")
        csillag = csillag + 1
    print("")


# =====================================================================
# 1. RÉSZ: A LISTA FELTÖLTÉSE ÉS KIÍRÁSA
# =====================================================================
"""
EMLÉKEZTETŐ
A lista olyan, mint Bence edzésnaplója: egy füzet, amelyben minden sor
egy nap. A sorokat sorszámmal (indexszel) érjük el, és az indexelés 0-tól indul:
futas[0] az 1. nap, futas[20] a 21. nap.

Bence hobbifutó. Az elmúlt 3 hét (21 nap) napi lefutott kilométereit egy
listában tároljuk. Az adatokat most egy 0 és 12 közötti véletlenszám adja.
A 0 azt jelenti, hogy aznap PIHENŐNAP volt.
"""

import random

# A seed olyan, mint egy pakli kártya, amit mindig pontosan ugyanúgy keverünk meg:
# a "véletlen" számok sorrendje minden futtatáskor ugyanaz lesz.
# Így a te eredményeid összevethetők a tanárodéval. Ezt a sort NE töröld!
random.seed(59)

"""
1. feladat ⭐
Töltsd fel a "futas" listát 21 darab 0 és 12 közötti véletlenszámmal
(random.randint), majd írd ki a listát egyben!
"""
futas = []
# TODO: ide írd a megoldást
nap = 0
while nap < 20:
    km = random.randint(0, 12)
    futas.append(km)



"""
2. feladat ⭐
Írd ki a lista tartalmát a példában látható módon!
PÉLDA:
1. nap: 7 km
2. nap: 4 km
...
21. nap: 2 km
"""
# TODO: ide írd a megoldást
while i < len(futas):
    print(f"{i}. nap: {futas[i]} km")
    i += 1


"""
3. feladat ⭐⭐
Írd ki a lista tartalmát hetenként, a napok nevével! Ha az adott napon
0 km volt, a "0 km" helyett a "pihenőnap" szó jelenjen meg.
Használj beágyazott ciklust (külső: hetek, belső: napok)!
PÉLDA:
1. hét:
Hétfő: 7 km
Kedd: pihenőnap
...
Vasárnap: 2 km

2. hét:
Hétfő: 5 km
...
💡 Tipp: az i. hét j. napjához tartozó index: i * 7 + j
"""
napok = ("Hétfő", "Kedd", "Szerda", "Csütörtök", "Péntek", "Szombat", "Vasárnap")
# TODO: ide írd a megoldást
pass


# =====================================================================
# 2. RÉSZ: ÖSSZEGZÉS, MEGSZÁMOLÁS, GRAFIKON
# =====================================================================
"""
EMLÉKEZTETŐ
ÖSSZEGZÉS: mint egy persely. Üresen (0) indul, és minden nap bedobjuk a napi összeget.
MEGSZÁMOLÁS: mint a strigulázás. Nem az értékeket adjuk össze, hanem minden
             találatnál húzunk egy vonalat (+1).

Példa (összegzés egy kis listán):
"""
pelda = [3, 5, 2]
osszeg = 0
k = 0
while k < len(pelda):
    osszeg += pelda[k]
    k += 1
print(f"Példa összeg: {osszeg}")        # 10

"""
4. feladat ⭐⭐
Írd ki, hogy Bence hetente és a teljes időszakban hány kilométert futott,
valamint a napi átlagot egy tizedesjegyre kerekítve!
Az átlagot tárold egy "atlag" nevű változóban, mert a 10. feladatban is kell!
PÉLDA:
1. hét: 34 km
2. hét: 26 km
3. hét: 53 km
Összesen: 113 km
Napi átlag: 5.4 km
💡 Tipp: f"{atlag:.1f}" egy tizedesjegyre kerekítve írja ki a számot.
⚠️ Melyik összeget kell MINDEN hét elején nullázni, és melyiket csak egyszer?
"""
# TODO: ide írd a megoldást
pass


"""
5. feladat ⭐
Számold meg, hány pihenőnapja volt Bencének, és hány olyan nap volt,
amikor legalább 10 km-t futott! (Egyetlen ciklussal oldd meg!)
PÉLDA:
Pihenőnapok száma: 2
Legalább 10 km-es napok száma: 5
"""
# TODO: ide írd a megoldást
pass


"""
6. feladat ⭐⭐
Készíts grafikont a futásokból! Minden naphoz annyi "*" jel kerüljön,
ahány kilométert aznap futott. Pihenőnapon a "(pihenő)" szöveg jelenjen meg.
PÉLDA:
1. nap: *******
2. nap: (pihenő)
3. nap: ************
...
21. nap: **
💡 Tipp: print("*", end="") nem tesz sortörést a csillag után.
"""
# TODO: ide írd a megoldást
pass


# =====================================================================
# 3. RÉSZ: KERESÉS ÉS ELDÖNTÉS
# =====================================================================
"""
EMLÉKEZTETŐ
LINEÁRIS KERESÉS: mint amikor a fiókokban keresed a kulcsodat. Az elsőtől
kezdve sorban kihúzod őket, és AMINT megtaláltad, abbahagyod. Ha az utolsó
fiókban sincs, akkor nincs meg.

Hasznos átváltás egy index (i) és a hét/nap között (7 napos hét):
   i // 7  ->  hányadik hét (0-tól számolva)
   i % 7   ->  a hét hányadik napja (0-tól számolva, 0 = Hétfő)
Példa: i = 9  ->  9 // 7 = 1 (2. hét),  9 % 7 = 2 (Szerda)
"""
print(f"\nA 9. index: {9 // 7 + 1}. hét, {napok[9 % 7]}")

"""
7. feladat ⭐⭐
Volt-e olyan nap, amikor Bence legalább 11 km-t futott?
Ha volt, írd ki az ELSŐ ilyen napot: a sorszámát, a hetet és a nap nevét is!
PÉLDA:
Volt ilyen nap: a(z) 17. napon (3. hét, Szerda) 12 km-t futott.
vagy
Nem volt ilyen nap.
⚠️ A ciklusfeltételben a sorrend fontos: előbb azt nézd, hogy i érvényes index-e!
"""
# TODO: ide írd a megoldást
pass


"""
8. feladat ⭐⭐
Igaz-e az az állítás, hogy volt 3 egymást követő nap, amikor Bence
minden nap TÖBBET futott, mint az előző napon?
Ha igen, írd ki az ELSŐ ilyen napokat és a távokat is!
PÉLDA:
Igaz az állítás.
Napok: 14., 15., 16.
Távok: 3 km, 6 km, 9 km
vagy
Nem igaz az állítás.
⚠️ Ne felejtsd el az "else" ágat!
"""
# TODO: ide írd a megoldást
pass


# =====================================================================
# 4. RÉSZ: SZÉLSŐÉRTÉK ÉS KIVÁLOGATÁS
# =====================================================================
"""
EMLÉKEZTETŐ
MAXIMUMKERESÉS: mint amikor a tornasorban a legmagasabb gyereket keresed.
Az elsőre azt mondod: "most te vagy a legmagasabb". Aztán végigmész a soron,
és ha jön egy magasabb, ő lesz az új "bajnok".
KIVÁLOGATÁS: mint egy szita. Ami átmegy a feltételen, az bekerül egy új listába.
"""

"""
9. feladat ⭐⭐
Melyik napon futotta Bence a leghosszabb távot?
FIGYELEM: ha több ilyen nap is van, a LEGUTOLSÓT írd ki!
PÉLDA:
Legtöbb lefutott táv: 12 km
Nap sorszáma: 18. (3. hét, Csütörtök)
💡 Tipp: gondold végig, mi a különbség a ">" és a ">=" között!
"""
# TODO: ide írd a megoldást
pass


"""
10. feladat ⭐⭐
Válogasd ki egy új listába azokat a napokat (indexeket), amikor Bence
TÖBBET futott, mint a napi átlag (a 4. feladat "atlag" változója)!
Írd ki, hány ilyen nap volt, és melyek ezek!
PÉLDA:
Átlag feletti napok száma: 4
Napok: 2. 7. 15. 20.
"""
# TODO: ide írd a megoldást
pass


# =====================================================================
# 5. RÉSZ: HIBAKERESÉS
# =====================================================================
"""
11. feladat ⭐⭐  HIBAKERESŐ FELADAT
Az alábbi kód azt próbálja kiírni, hogy melyik héten futott Bence a legtöbbet.
A kód lefut, de ROSSZ eredményt ad! Hasonlítsd össze a 4. feladat eredményével.
Keresd meg és javítsd ki a hibákat (kettő van)!
PÉLDA (helyes működésnél):
A legerősebb hét: 2. hét (47 km)
💡 Tipp: írd ki a hetiosszeg értékét minden hét végén, és figyeld, mi történik!
"""
het = 0
nap = 0
hetiosszeg = 0
legjobb_het = 0
legjobb_osszeg = 0
while het < len(futas) // 7:
    while nap < 7:
        hetiosszeg += futas[het * 7 + nap]
        nap += 1
    if hetiosszeg > legjobb_osszeg:
        legjobb_osszeg = hetiosszeg
        legjobb_het = het
    het += 1
print(f"\nA legerősebb hét: {legjobb_het + 1}. hét ({legjobb_osszeg} km)")


# =====================================================================
# 6. RÉSZ: ZÁRÓFELADAT ÉS BÓNUSZ
# =====================================================================
"""
12. feladat ⭐⭐⭐  ZÁRÓFELADAT: Heti jelentés
Készíts heti jelentést! Minden hétről egy sorban írd ki:
  - a heti összes kilométert (összegzés),
  - a pihenőnapok számát (megszámolás),
  - a hét legjobb napját a nevével és a távval (maximumkeresés).
Ha egy héten több legjobb nap is van, az elsőt írd ki.
PÉLDA:
===== HETI JELENTÉS =====
1. hét: összesen 34 km | pihenőnap: 1 | legjobb nap: Csütörtök (11 km)
2. hét: összesen 26 km | pihenőnap: 2 | legjobb nap: Hétfő (9 km)
3. hét: összesen 53 km | pihenőnap: 0 | legjobb nap: Szombat (12 km)
💡 Tipp: mindhárom értéket a külső ciklus elején kell "alaphelyzetbe" állítani.
"""
# TODO: ide írd a megoldást
pass


"""
13. feladat ⭐⭐⭐  BÓNUSZ: A leghosszabb edzéssorozat
Hány napig tartott Bence leghosszabb edzéssorozata, vagyis a leghosszabb
olyan szakasz, amikor egymás után minden nap futott (nem volt pihenőnap)?
Írd ki azt is, hányadik naptól hányadik napig tartott!
PÉLDA:
A leghosszabb edzéssorozat: 6 nap (9. naptól 14. napig)
vagy
Nem volt egyetlen edzésnap sem.
💡 Tipp: két számláló kell. Az egyik a MOSTANI sorozat hossza (pihenőnapnál
   visszaáll 0-ra), a másik az EDDIGI LEGJOBB sorozat hossza.
⚠️ Mi történik, ha a leghosszabb sorozat pont a 21. nappal ér véget?
"""
# TODO: ide írd a megoldást
pass


"""
=====================================================================
  AMIT MA GYAKOROLTUNK
=====================================================================
  ✅ Beágyazott while ciklus (külső: sorok/hetek, belső: oszlopok/napok)
  ✅ A belső számláló nullázása a külső ciklus ELEJÉN
  ✅ Lista feltöltése véletlenszámokkal (random.randint, random.seed)
  ✅ Index átváltása hétre és napra: i * 7 + j, i // 7, i % 7
  ✅ Összegzés, megszámolás, átlag
  ✅ Lineáris keresés és eldöntés (feltételes ciklus vagy break)
  ✅ Maximumkeresés: ">" (első) és ">=" (utolsó előfordulás)
  ✅ Kiválogatás új listába
  ✅ Hibakeresés kiírással ("debug print")
  ✅ Sorozat keresése két számlálóval
=====================================================================
"""