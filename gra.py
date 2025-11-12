import random, time
print("----WOJNY WOJOWNIKOW----\n")
time.sleep(0.1)
inp = input("WPISZ IMIE WOJOWNIKU: ")
time.sleep(0.1)
#hp0 atak1 mikstury2 imie3
gracz = [100, 19, 3, inp]
# 0xp, 1lvl, 2next-lvl
staty = [0, 1, 100]
# nazwa0 hp1, atak2, 3+exp
enemies= [
    ["Lobuz", 37, 8, 10],
    ["Złodziej", 39, 12, 20],
    ["Najemnik", 45, 13, 30],
    ["Rycerz", 65, 15, 40],
    ["Dowodca", 80, 16, 60],
    ["Czarodziej", 100, 20, 100]
]
teksty_atakowe = ["Zręczny cios!", "Mocny cios!", "Ostry cios!", "Szybki atak!", "Cios w głowe!", "Szarża!"]
r= 0
while True: 
    r += 1 
    print("\n----WALKA", r, "----")
    time.sleep(0.3)
    w = enemies[random.randint(0, len(enemies))].copy()
    print("ENEMY: ", w[0])
    czy_bronil_sie = False
    while w[1] >0 and gracz[0]>0:
        print("\nHP: ", gracz[0],"Atak:", gracz[1])
        print("Nazwa: ", w[0],"HP: ", w[1],"Atak: ", w[2])
        time.sleep(0.3)
        akcja = input("\na=Atak\nb=Obrona\nc=Mikstura: ").lower()
        print("\n") 
        time.sleep(0.1)
        if akcja == "a":
            dmg =(random.randint(gracz[1]-9,gracz[1]+7))
            if random.randint(1,67)<= 15:
                dmg *= 2
                print(random.randint(0, len(teksty_atakowe)))
            if dmg > 0:
                w[1] -= dmg
            print(f"\nZadajesz {dmg} obrazen przeciwnikowi")
            time.sleep(0.3)
        elif akcja == "b":
            print("Bronisz sie")
            czy_bronil_sie = True
            time.sleep(0.3)
        elif akcja == "c":
            if gracz[2] > 0:
                gracz[0] += 25 
                gracz[2] -= 1
                print("\nUzywasz mikstury! HP +25\nZostalo: ", gracz[2])
                time.sleep(0.3)
            else:
                print("\nNie masz juz mikstur!")
                time.sleep(0.3)
        else:
            print("Nie rozumiem komendy - tracisz ture!")
            time.sleep(0.3)
        if w[2]>0:
            enemy_dmg=random.randint(w[2]-10, w[2]+4)-gracz[2]
            if enemy_dmg<0:
                enemy_dmg = 0
            if czy_bronil_sie:
                enemy_dmg = enemy_dmg//2
                czy_bronil_sie = False
            gracz[0] -=enemy_dmg
            print(f"{w[0]} zadaje Ci {enemy_dmg} obrazen")
            time.sleep(0.3)
        if w[1] <=0:
            print(f'Zabiles {w[0]}')
            time.sleep(0.3)
            if random.randint(1,15)>8:
                gracz[2]+=1
                print(f"Dostales miksure teraz masz ich {gracz[2]}")
                time.sleep(0.1)
            if random.randint(0,4)<2:
                print(f"Dostajesz dodatkowe {random.randint(1,20)}HP\nGratulacje!!!")
                time.sleep(0.1)
            staty[0] += w[3]
            if staty[0] >= staty[2]:
                staty[1]+=1
                staty[0] -= staty[2]
                gracz[0] += 25
                staty[2] = int(staty[2]*1.2)
                print(f"Zdobyles nastepny poziom({staty[1]})\nDostajesz dodatkowe +25HP\nGratulacje!!!")
                time.sleep(0.2)
            break
    if gracz[0] <0:
        print(f'PRZEGRALES {inp}')
        time.sleep(0.3)
        aaaa=input("Czy chcesz rzucić koscia i dostać na następne rundy tylko 30HP,\nale miec szanse na odrodzenie?\nUWAGA: Jesli komenda bedzie nie zrozumiana PRZEGRYWASZ (t/n): ").lower()
        if aaaa=="t":
            abc=int(random.randint(1,6))
            if abc >= 4:
                print(f"Grasz dalej wylosowales {abc}")
                gracz[0] = 30
                time.sleep(0.1)
            else:
                print(f"Definitywnie przegrales, bo wylosowales {abc}")
                time.sleep(0.1)
        break
    kontynuowac= input("Czy chcesz kontynuowac? (t/n)")
    if kontynuowac == "t":
        continue
    else:
        break
    time.sleep(1)
print(f"----KONIEC GRY----")
print(f"{inp} ZDOBYLES:\nPOZIOM: {staty[1]} EXP: {staty[0]}/{staty[2]}\nHP: {gracz[0]} MIKSTURY: {gracz[2]}")
