#Ülesanne 06 24.11.2026 Roland Arro IT-26
import math
import turtle
nurk = math.tan(53)
h = 4.4
kaugus = abs(h/nurk)
pikkus = math.sqrt((h**2)+(kaugus**2))

print(f"Kaugus: {kaugus:.2f}, Pikkus: {pikkus:.2f}")
kordaja = 30
turtle.fd(kaugus*kordaja)
turtle.lt(90)
turtle.fd(h*kordaja)
turtle.lt(113.5) #ei tea kust 113.5 tuleb
turtle.fd(pikkus*kordaja)

turtle.fd(pikkus)

turtle.done()