#Roland Arro 10.12.2026

#10 Täienda eelmist ülesannet ja kasutaja käest küsitakse vastust


#9 Loo programm, mis loob suvalised tehted 1-100 arvudega
import random
tehted = ["/", "*", "-", "+"]
skoor = 0
for _ in range(0,11):
    nr1 = random.randint(1,10)
    nr2 = random.randint(1,10)
    tehe = random.choice(tehted)
    if tehe == "/":
        vastus =int(input(f"{nr1}{tehe}{nr2} ="))
        if vastus == nr1/nr2:
            skoor +=1
            print("õige")
        else:
            print("vale")
            
    if tehe == "*":
        vastus =int(input(f"{nr1}{tehe}{nr2} ="))
        if vastus == nr1*nr2:
            skoor +=1
            print("õige")
        else:
            print("vale")
    if tehe == "-":
        vastus =int(input(f"{nr1}{tehe}{nr2} ="))
        if vastus == nr1-nr2:
            skoor +=1
            print("õige")
        else:
            print("vale")
    if tehe =="+":
        vastus =int(input(f"{nr1}{tehe}{nr2} ="))
        if vastus == nr1+nr2:
            skoor +=1
            print("õige")
        else:
            print("vale")
print("skoor ",skoor)
    



#8 Koosta programm, mis genereerib ja kuvab korrutustabeli, kus iga number korrutatakse iseendaga:
# for i in range(0,11):
#     print(i,"x",i,"=",i*i)


#7 Sulle on saadetud õpilaste keskmised hinded, mille lisasid loendisse. Eralda hinded ning leia kogu rühma parim ja kehvem tulemus ning keskmine hinne.
#ryhma_hinded = ["Mari 4.9", "Jüri 3.1", "Kadri 4.6", "Marko 4.7", "Liis 4.9", "Andres 4.2", "Anu 4.7", "Martin 4.2", "Piret 4.2", "Tõnu 4.1"]
#nimed = []
#hinded = []
#for nimi in ryhma_hinded:
#    nimed.append(nimi.split(" ")[0])
#    hinded.append(float(nimi.split(" ")[1]))

#print(nimed[hinded.index(max(hinded))])
#print(nimed[hinded.index(min(hinded))])
#print(sum(hinded)/len(hinded))



#6 Kuva nimekirjast unikaalsed nimed:
# nimed = ['Martin', 'Tõnu', 'Andres', 'Tõnu', 'Andres', 'Andres', 'Andres', 'Tõnu', 'Marko', 'Mari', 'Jüri', 'Liis', 'Marko', 'Piret', 'Anu']
# unik = []
# 
# 
# for i in nimed:
#     if i not in unik:
#         unik.append(i)
#         print(i)





