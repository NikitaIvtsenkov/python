# Ilmaennustuse rakendus (and)
# Sinu ülesanne on luua lihtne Pythoni programm, mis aitab kasutajal valida sobiva riietuse vastavalt ilmale.
# Kasutaja sisestab temperatuuri (Celsius). Kui temperatuur on alla 0 kraadi, peab programm väljastama soovituse kanda talveriideid.
# Kui temperatuur on vahemikus 0 kuni 15 kraadi, peaks programm soovitama kanda kevad-sügis rõivaid.
# Kui temperatuur on üle 15 kraadi, soovitab programm kanda suveriideid.
# Kasuta if, elif ja else lauseid selle ülesande lahendamiseks.
import random

a = random.randint(1,10)
b = random.randint(1,10)
tehe = a + b
vastus = int(input(f"{a}+{b}="))
if tehe == vastus:
    print("TUBLI")
else:
    print("EI OLE TUBLI")

print("------------")




# Nikita Ivtsenkov 24.11.26
# Vanusepiiranguga üritus
# Sa oled loomas programmi, mis aitab kontrollida, kas inimesed vastavad vanusepiirangu nõuetele üritusel osalemiseks.
# Programm palub kasutajal sisestada oma vanuse. Kui vanus on vähemalt 18 aastat, siis programm annab teada, et kasutaja võib üritusele siseneda.
# Kui vanus on alla 18, siis programm teatab, et üritusele sisenemiseks ei ole piisavalt vana.
# Kasuta if ja else lauseid, et luua see vanusekontrolli programm.

vanus = int(input("Sisesta vanus: "))

if vanus < 18:
    print("Ei saa")
else:
    print("OK")
