# ============================================================================
# CVIČENIA NA PRECVIČENIE STRINGOV V PYTHONE
# ============================================================================

# ============================================================================
# PRÍKLAD 1: Základné operácie so stringmi
# ============================================================================
"""
Vytvorte string s vašim menom a priezviskom.
Vypíšte ho veľkými písmenami, malými písmenami a s prvým veľkým písmenom.
"""

# Vaše riešenie:

M = ("anton petrík")
print(M.upper())
print(M.lower())
print(M.capitalize())
a=M.find(" ")
print(M[:a].capitalize(),M[a+1:].capitalize())

# ============================================================================
# PRÍKLAD 2: Zisťovanie dĺžky a počítanie znakov
# ============================================================================
"""
Máte vetu: "Python je skvelý programovací jazyk"
Zistite dĺžku vety a koľkokrát sa v nej vyskytuje písmeno 'a'.
Výsledky vypíšte vo formáte: "Dĺžka: X, Počet 'a': Y"
"""

# Vaše riešenie:

veta = "Python je skvelý programovací jazyk"
b=veta.count(" ")
c=veta.count("a")
print("Dĺžka:",len(veta)-b)
print("počet ""a"":",c)

# ============================================================================
# PRÍKLAD 3: Hľadanie a nahrádzanie
# ============================================================================
"""
Máte string: "Učím sa Java. Java je záživná."
Nahraďte všetky výskyty "Java" slovom "Python".
Vypíšte pôvodný aj nový text.
"""

# Vaše riešenie:

text = "Učím sa Java. Java je záživná."
print(text)
l = text.replace("Java", "Python")
print(l)

# ============================================================================
# PRÍKLAD 4: Rozdeľovanie stringov
# ============================================================================
"""
Máte email: "jan.novak@example.com"
Rozdeľte ho na používateľské meno a doménu pomocou split().
Vypíšte vo formáte: "Používateľ: XXX, Doména: YYY"
"""

# Vaše riešenie:

email = "jan.novak@example.com"
e=email.split("@")
print("Použivatel:",e[0])
print("Doména:",e[1])

# ============================================================================
# PRÍKLAD 5: Práca s medzerami
# ============================================================================
"""
Máte string: "   Python   "
Odstráňte medzery na začiatku, na konci a na oboch stranách.
Vypíšte všetky tri varianty (každú v apostrofoch aby boli vidieť medzery).
"""

# Vaše riešenie:

text = "   Python   "
f = text.replace(" ", "")
s = text.split("Python")
print("'",f,s[1],"'",sep="")
print("'",s[0],f,"'",sep="")
print("'",f,"'",sep="")

# ============================================================================
# PRÍKLAD 6: Overovanie obsahu stringu
# ============================================================================
"""
Napíšte program, ktorý overí, či string obsahuje iba číslice.
Otestujte na týchto stringoch: "12345", "123abc", "3.14"
Pre každý vypíšte, či je číselný alebo nie.
"""

# Vaše riešenie:

test1 = "12345"
test2 = "123abc"
test3 = "3.14"
inp = (test1)
for i in range(0,3):
    if inp.find(".") >0:
        i=inp.split(".")
        if i[0].isdigit() == True and i[1].isdigit() == True:
            print("je číselný")
        else:
            print("není číselný")
    else:
        if inp.isdigit() == True:
            print("je číselný")
        else:
            print("není číselný")
    if inp==test1:
        inp=test2
    else:
        inp=test3

# ============================================================================
# PRÍKLAD 7: Spájanie stringov
# ============================================================================
"""
Máte zoznam slov: ["Python", "je", "super"]
Spojte ich do jednej vety pomocou join() (oddelené medzerami).
Bonus: Spojte ich aj pomocou pomlčky "-".
"""

# Vaše riešenie:

slova = ["Python", "je", "super"]
g=" ".join(slova)
h="-".join(slova)
print(g)
print(h)

# ============================================================================
# PRÍKLAD 8: Hľadanie pozície podreťazca
# ============================================================================
"""
V stringu "Programovanie v Pythone je zábavné"
Nájdite pozíciu slova "Python" pomocou find() a index().
Vypíšte obe pozície.
Bonus: Skúste nájsť slovo "Java" pomocou find() - čo sa stane?
"""

# Vaše riešenie:

txt = "Programovanie v Pythone je zábavné"
p=txt.find("Python")
o=txt.index("Python")
u=txt.find("Java")
#r=txt.index("Java")
print(p,u)
print(o)#r

#Ak hľadám niečo čo v stringu není index() mi dá error zatial čo find() mi dá -1

# ============================================================================
# PRÍKLAD 9: Kontrola začiatku a konca stringu
# ============================================================================
"""
Máte názov súboru: "dokument.pdf"
Skontrolujte, či sa končí príponou .pdf.
Skontrolujte, či sa začína slovom "dokument".
Vypíšte výsledky oboch kontrol.
"""

# Vaše riešenie:

nazov = "dokument.pdf"
if nazov.rfind("dokument") == 0:
    print("Názov je dokument")
else:
    print("Názov není dokument")
if nazov.rfind(".pdf") == len(nazov) - 4:
    print("Typ súboru je pdf")
else:
    print("Typ súboru nie je pdf")

# ============================================================================
# PRÍKLAD 10: Formátovanie stringov
# ============================================================================
"""
Vytvorte vizitku s týmito údajmi:
Meno: "Anna Kováčová", Vek: 25, Mesto: "Bratislava"

Použijte f-stringy na vytvorenie pekne formátovaného výstupu.
Vizitka by mala vyzerať takto:

========================================
Meno: Anna Kováčová
Vek: 25 rokov
Mesto: Bratislava
========================================
"""

# Vaše riešenie:
meno = "Anna Kováčová"
vek = 25
mesto = "Bratislava"

print("="*30)
print(f"Meno: {meno}")
print(f"Vek: {vek}")
print(f"Mesto: {mesto}")
print("="*30)

# ============================================================================
# KONIEC CVIČENÍ
# ============================================================================
print("\n" + "="*50)
print("Všetky cvičenia dokončené!")
print("="*50)
