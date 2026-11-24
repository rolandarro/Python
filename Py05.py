#Ülesanne 05 24.11.2026 Roland Arro IT-26

#Vanusepiiranguga üritus

#vanus = int(input ("Sisesta vanus: "))

#if vanus < 18:
#    print("Ei saa")
#else:
#    print("OK")

#Matemaatika test (randint)
import random

a = random.randint(1,10)
b = random.randint(1,10)
tehe = a + b
vastus = int(input(f"{a}+{b}="))
if tehe == vastus:
    print("õige")
else:
    print("jama")
    


