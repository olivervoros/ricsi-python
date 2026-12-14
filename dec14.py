# ============================================================
#  MIT ÍR KI A KÓD? - KIMENET-TIPPELŐ GYAKORLÓ
#  Listák • Lista-műveletek • if / else • for ciklus
#  while ciklus • Beágyazott while
#  DIÁK VÁLTOZAT
# ============================================================
#
#  Hogyan használd ezt a fájlt?
#  1. Olvasd el az EMLÉKEZTETŐ részt minden téma elején.
#  2. Olvasd el a feladat kódját, és FUTTATÁS NÉLKÜL találd ki,
#     mit ír ki! Írd le a tippedet a "✏️ A te tipped" sorok alá.
#  3. Csak ezután futtasd a fájlt, és hasonlítsd össze a tippedet
#     a valódi kimenettel.
#  4. Ha eltér: keresd meg, melyik sornál "tévedtél el".
#     💡 Segít, ha papíron vezeted a változók értékét
#        (pl. egy kis táblázatban: i | szam | osszeg).
#
#  ⭐   = könnyű
#  ⭐⭐ = közepes
#
#  💡 A feladatok számozása az előző órától folytatódik (43-tól).
#  💡 A 43-53. feladatokban mindig van ciklus és if/else is.
#  💡 Minden feladat elején a program kiír egy "--- 43. feladat ---"
#     sort, hogy futtatás után könnyen megtaláld a kimeneteket.
#     Ezt a sort NEM kell beleírnod a tippedbe.
# ============================================================


# ============================================================
# 1. TÉMA: LISTÁK (indexelés, szeletelés)
# ============================================================
#
# 🏢 EMLÉKEZTETŐ
# A lista olyan, mint egy társasház postaládasora. Minden ládának
# van egy sorszáma (INDEX), és a számozás 0-tól indul!
#   lista[0]    → az első láda
#   lista[-1]   → az utolsó láda (hátulról az első)
#   len(lista)  → hány láda van összesen
#
# Szeletelés: lista[eleje:vége:lépés]
#   lista[1:4]  → az 1., 2., 3. elem (a 4. már NEM!)
#   lista[:2]   → az elejétől a 2. előttig
#   lista[3:]   → a 3.-tól a végéig
#   lista[::2]  → minden második elem
#   lista[::-1] → az egész lista visszafelé
#
# ⚠️ A szelet "vége" mindig kimarad, mint a range()-nél.
# ------------------------------------------------------------


# 43. feladat ⭐
print("\n--- 43. feladat ---")
gyumolcsok = ["alma", "körte", "szilva", "barack"]
print(len(gyumolcsok))
for i in range(len(gyumolcsok)):
    if i == 0 or i == len(gyumolcsok) - 1:
        print(i, gyumolcsok[i])
    else:
        print(i, "-")

# ✏️ A te tipped (mit ír ki?):
#
#


# 44. feladat ⭐
print("\n--- 44. feladat ---")
szamok = [10, 20, 30, 40, 50, 60]
for szam in szamok[1:4]:
    if szam > 25:
        print(szam, "nagy")
    else:
        print(szam, "kicsi")
print(szamok[:2], szamok[3:])

# ✏️ A te tipped (mit ír ki?):
#
#


# 45. feladat ⭐⭐
print("\n--- 45. feladat ---")
betuk = ["a", "b", "c", "d", "e", "f"]
for b in betuk[::-1]:
    if b in "aeiou":
        print(b.upper(), end=" ")
    else:
        print(b, end=" ")
print()
print(betuk[::2], betuk[-3:-1])

# ✏️ A te tipped (mit ír ki?):
#
#


# 46. feladat ⭐⭐
print("\n--- 46. feladat ---")
lista = [3, 8, 1, 6]
for szam in [8, 5, 1]:
    if szam in lista:
        print(szam, "benne van, indexe:", lista.index(szam))
    else:
        print(szam, "nincs benne")
print(lista[lista[2]])

# ✏️ A te tipped (mit ír ki?):
# 💡 Tipp az utolsó sorhoz: előbb azt számold ki, mi a lista[2]!
#
#


# ============================================================
# 2. TÉMA: LISTA-MŰVELETEK
# ============================================================
#
# 🛒 EMLÉKEZTETŐ
# A lista olyan, mint a bevásárlókosár:
#   append(x)    → beteszed a kosár VÉGÉRE
#   insert(i, x) → beteszed az i. helyre, a többi hátrébb csúszik
#   remove(x)    → kiveszed az ELSŐ x-et (csak az elsőt!)
#   pop()        → kiveszed az utolsót, és a KEZEDBE adja
#   pop(i)       → kiveszed az i. elemet
#   index(x)     → megmondja, hányadik helyen van x
#   sort()       → helyben rendezi a kosarat, és None-t ad vissza
#   sorted(lista)→ egy ÚJ, rendezett kosarat ad, a régi marad
#   copy()       → valódi másolat
#
# ⚠️ b = a  NEM másolat! Olyan, mintha két névtáblát tennél
#    ugyanarra a kosárra.
# ------------------------------------------------------------


# 47. feladat ⭐
print("\n--- 47. feladat ---")
kosar = ["kenyér"]
for termek in ["tej", "sajt", "vaj"]:
    if termek == "sajt":
        kosar.insert(0, termek)
    else:
        kosar.append(termek)
print(kosar)
print(len(kosar))

# ✏️ A te tipped (mit ír ki?):
#
#


# 48. feladat ⭐⭐
print("\n--- 48. feladat ---")
szamok = [5, 2, 9, 2, 7]
szamok.remove(2)
print(szamok)
while len(szamok) > 1:
    kivett = szamok.pop(0)
    if kivett > 5:
        print(kivett, "nagy")
    else:
        print(kivett, "kicsi")
print(szamok)

# ✏️ A te tipped (mit ír ki?):
#
#


# 49. feladat ⭐⭐
print("\n--- 49. feladat ---")
eredeti = [3, 1, 4]
rendezett = sorted(eredeti)
for i in range(3):
    if eredeti[i] == rendezett[i]:
        print(i, "egyezik")
    else:
        print(i, "eltér")
eredmeny = eredeti.sort()
print(eredeti, eredmeny)

# ✏️ A te tipped (mit ír ki?):
#
#


# 50. feladat ⭐⭐
print("\n--- 50. feladat ---")
a = [1, 2, 3]
b = a
c = a.copy()
for szam in [4, 5]:
    if szam % 2 == 0:
        b.append(szam)
    else:
        c.append(szam)
print(a)
print(b)
print(c)

# ✏️ A te tipped (mit ír ki?):
#
#


# ============================================================
# 3. TÉMA: ELÁGAZÁSOK (if / elif / else)
# ============================================================
#
# 🧭 EMLÉKEZTETŐ
# Egy if / elif / else lánc olyan, mint egy útelágazás:
# felülről lefelé nézi a táblákat, és az ELSŐ igaz irányba megy.
# A többi táblát utána már meg sem nézi!
#
# Két külön if viszont két külön útelágazás: mindkettőnél újra
# dönt a program.
#
#   and → mindkét feltételnek igaznak kell lennie
#   or  → elég, ha az egyik igaz
#   x % 2 == 0 → x páros
#
# ⚠️ Ha a feltétel > (nagyobb), akkor a határ maga NEM számít bele:
#    25 > 25 hamis!
# ------------------------------------------------------------


# 51. feladat ⭐
print("\n--- 51. feladat ---")
for homerseklet in [30, 25, 15]:
    if homerseklet > 25:
        print(homerseklet, "Strandidő!")
    elif homerseklet > 15:
        print(homerseklet, "Kellemes idő.")
    else:
        print(homerseklet, "Vegyél kabátot!")

# ✏️ A te tipped (mit ír ki?):
#
#


# 52. feladat ⭐⭐
print("\n--- 52. feladat ---")
for pont in [95, 60, 30]:
    if pont >= 50:
        print(pont, "Átment")
    if pont >= 80:
        print(pont, "Jó munka")
    elif pont >= 90:
        print(pont, "Kiváló")
    else:
        print(pont, "Gyenge")

# ✏️ A te tipped (mit ír ki?):
# 💡 Figyeld meg: hány külön if van a ciklusban?
#
#


# 53. feladat ⭐⭐
print("\n--- 53. feladat ---")
y = -1
for x in [7, 2, 8, 4]:
    if x > 5 and y > 0:
        print(x, "A")
    elif x > 5 or y > 0:
        if x % 2 == 0:
            print(x, "B")
        else:
            print(x, "C")
    else:
        print(x, "D")
    y += 1

# ✏️ A te tipped (mit ír ki?):
# 💡 Figyelj: az y minden kör VÉGÉN eggyel nő!
#
#


# ============================================================
# 4. TÉMA: FOR CIKLUS
# ============================================================
#
# 🏃 EMLÉKEZTETŐ
# A for ciklus olyan, mint a futás a pályán, ahol előre tudod,
# hány kört mész. Végigmegy egy sorozat minden elemén.
#   range(1, 6)     → 1, 2, 3, 4, 5
#   range(1, 6, 2)  → 1, 3, 5        (kettesével lép)
#   for elem in lista:   → a lista minden elemén végigmegy
#
#   print(i, end=" ") → nem tesz új sort, csak egy szóközt
# ------------------------------------------------------------


# 54. feladat ⭐
print("\n--- 54. feladat ---")
for i in range(1, 6, 2):
    print(i, end=" ")
print("Vége")

# ✏️ A te tipped (mit ír ki?):
#
#


# 55. feladat ⭐⭐
print("\n--- 55. feladat ---")
osszeg = 0
for szam in [3, 6, 2, 8, 5]:
    if szam > 4:
        osszeg += szam
print(osszeg)

# ✏️ A te tipped (mit ír ki?):
#
#


# 56. feladat ⭐⭐
print("\n--- 56. feladat ---")
szavak = ["kutya", "ló", "elefánt", "cica"]
leghosszabb = ""
for szo in szavak:
    if len(szo) > len(leghosszabb):
        leghosszabb = szo
print(leghosszabb, len(leghosszabb))

# ✏️ A te tipped (mit ír ki?):
#
#


# ============================================================
# 5. TÉMA: WHILE CIKLUS
# ============================================================
#
# 🔋 EMLÉKEZTETŐ
# A while ciklus olyan, mint egy telefon, ami addig megy, AMÍG
# van töltés. Minden kör előtt megnézi a feltételt: ha igaz,
# fut még egy kört; ha hamis, megáll.
#
# ⚠️ A feltételt mindig a kör ELEJÉN nézi meg. Ha a kör közben
#    a változó "túlszalad", a kör attól még végigfut.
# ------------------------------------------------------------


# 57. feladat ⭐
print("\n--- 57. feladat ---")
szamlalo = 10
while szamlalo > 0:
    print(szamlalo, end=" ")
    szamlalo -= 3
print()
print("szamlalo =", szamlalo)

# ✏️ A te tipped (mit ír ki?):
#
#


# 58. feladat ⭐⭐
print("\n--- 58. feladat ---")
n = 1
lepes = 0
while n < 50:
    n = n * 3
    lepes += 1
print(n, lepes)

# ✏️ A te tipped (mit ír ki?):
#
#


# 59. feladat ⭐⭐
print("\n--- 59. feladat ---")
verem = ["A", "B", "C", "D"]
while len(verem) > 1:
    elem = verem.pop()
    print(elem, end=" ")
print()
print(verem)

# ✏️ A te tipped (mit ír ki?):
#
#


# ============================================================
# 6. TÉMA: BEÁGYAZOTT WHILE CIKLUS
# ============================================================
#
# 🕐 EMLÉKEZTETŐ
# Gondolj egy órára:
#   - a percmutató körbemegy       → BELSŐ ciklus
#   - minden teljes kör után az óramutató egyet lép → KÜLSŐ ciklus
# A belső ciklus a külső MINDEN egyes körében elölről végigfut,
# de csak akkor, ha a belső számlálót újra visszaállítjuk!
# ------------------------------------------------------------


# 60. feladat ⭐
print("\n--- 60. feladat ---")
kulso = 1
while kulso <= 2:
    belso = 1
    while belso <= 3:
        print(kulso, belso)
        belso += 1
    kulso += 1

# ✏️ A te tipped (mit ír ki?):
#
#


# 61. feladat ⭐⭐
print("\n--- 61. feladat ---")
sor = 1
oszlop = 1
while sor <= 3:
    while oszlop <= 3:
        print("*", end="")
        oszlop += 1
    print()
    sor += 1

# ✏️ A te tipped (mit ír ki?):
# 💡 Nézd meg jól, HOL kap értéket az oszlop változó!
#
#


# ============================================================
# 🏆 ZÁRÓ FELADAT ⭐⭐ (minden téma együtt)
# ============================================================

# 62. feladat ⭐⭐
print("\n--- 62. feladat ---")
szamok = [4, 7, 2, 9, 6]
paros = []
i = 0
while i < len(szamok):
    if szamok[i] % 2 == 0:
        paros.append(szamok[i])
    else:
        j = 0
        while j < 2:
            print(szamok[i], end=" ")
            j += 1
    i += 1
print()
print(paros)
for p in paros:
    print(p * 10, end=" ")
print()

# ✏️ A te tipped (mit ír ki?):
# 💡 Tipp: vezesd papíron, mi történik i = 0, 1, 2, 3, 4 esetén!
#
#


# ============================================================
# ✅ AMIT MA GYAKOROLTUNK
# ============================================================
#
#  LISTÁK       lista[0], lista[-1], len(lista), range(len(lista))
#               lista[1:4], lista[:2], lista[3:], lista[::-1]
#               x in lista
#
#  MŰVELETEK    append, insert, remove (csak az elsőt!), pop, pop(0), index
#               sort() → None   •   sorted() → új lista
#               b = a (ugyanaz a lista)  •  a.copy() (másolat)
#
#  ELÁGAZÁS     if / elif / else: az ELSŐ igaz ág fut le
#               két külön if: mindkettő külön dönt
#               and, or, x % 2 == 0
#
#  FOR          range(eleje, vége, lépés)  •  end=" "
#               gyűjtés ciklusban: osszeg += szam
#
#  WHILE        a feltételt a kör ELEJÉN nézi
#               a változó "túlszaladhat" (pl. -2)
#
#  BEÁGYAZOTT   a belső számlálót a külső ciklusban kell
#  WHILE        visszaállítani, különben a belső csak egyszer fut!
#
#  Szép munka! 🎉
# ============================================================