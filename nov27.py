# változók, típusok

# Lista

# APPEND
bevasarlo_lista = ["kenyér", "tojás", "alma"]

bevasarlo_lista.append("tej")

print(bevasarlo_lista)
# ['kenyér', 'tojás', 'alma', 'tej']

# INSERT
lista = ["kenyér", "tojás"]
lista.insert(0, "kávé")   # a 0. helyre, azaz a legelejére
print(lista)  # ['kávé', 'kenyér', 'tojás']

# EXTEND
lista = ["kenyér"]
lista.extend(["sajt", "vaj"])
print(lista)  # ['kenyér', 'sajt', 'vaj']

# REMOVE
lista = ["alma", "tej", "alma"]
lista.remove("alma")
print(lista)  # ['tej', 'alma']

# POP
lista = ["kenyér", "tojás", "tej"]
utolso = lista.pop()      # alapból az utolsót veszi ki
print(utolso)  # tej
print(lista)   # ['kenyér', 'tojás']

elso = lista.pop(0)       # megadhatod a helyet is
print(elso)    # kenyér

# INDEXELÉS és SZELETELÉS
lista = ["a", "b", "c", "d", "e"]
print(lista[0])    # a       (első)
print(lista[-1])   # e       (utolsó)
print(lista[1:3])  # ['b', 'c']  (1-től 3-ig, a 3. már nincs benne)
lista[0] = "X"     # elem cseréje
print(lista)       # ['X', 'b', 'c', 'd', 'e']

# LEN
lista = ["kenyér", "tojás", "tej"]
print(len(lista))  # 3

# IN
lista = ["kenyér", "tej"]
print("tej" in lista)    # True
print("sajt" in lista)   # False

if "sajt" not in lista:
    lista.append("sajt")

# Ciklusok

lista = ["kenyér", "tojás", "tej"]

for tetel in lista:
    print("Megvenni:", tetel)
# Megvenni: kenyér
# Megvenni: tojás
# Megvenni: tej

lista = ["kenyér", "tojás", "tej"]

for sorszam, tetel in enumerate(lista, start=1):
    print(f"{sorszam}. {tetel}")
# 1. kenyér
# 2. tojás
# 3. tej

szamlalo = 5

while szamlalo > 0:
    print(szamlalo)
    szamlalo -= 1   # ha ezt elfelejted, végtelen ciklus lesz!

print("Kilövés! 🚀")

jelszo = ""

while jelszo != "python123":
    jelszo = input("Add meg a jelszót: ")

print("Belépés sikeres!")

# Elágazások 

# Input