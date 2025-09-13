import math
PI = math.pi
PIERWIASTEK = math.sqrt(3)
print("a - plaskie pola b - plaskie obwody  c - bryly pola d - bryly objetosc e - twierdzenie pitagorasa f - kalkulator liczb wymiernych")
inp = input("a / b / c / d / e / f ?")
#plaskie pola
if "a" == inp:
    print('''
    a - pole kwadatu
    b - pole prostokata
    c - pole trojkata
    d - pole trapezu
    e - pole kola
    f - pole rombu
    g - pole rownolegloboku
    h - pole trojkata rownobocznego
    i - pole rombu z przekatnych
    j - pole szesciokata foremnego
    ''')
    inp = input("? ")
    if inp == "a":
        a = float(input("a = "))
        print(f"pole Kwadratu o boku {a} = {a**2}")
    if inp == "b":
        a = float(input("a = "))
        b = float(input("b = "))
        print(f"pole prostokata o bokach {a} i {b} = {a*b}")
    if inp == "c":
        a = float(input("a = "))
        h = float(input("h = "))
        print(f"pole trojkata o boku {a} i wysokosci {h} = {a*h/2}")
    if inp == "d":
        a = float(input("a = "))
        b = float(input("b = "))
        h = float(input("h = "))
        print(f"pole trapezu o podstawach {a} i {b} i wysokosci {h} = {(a+b)*h/2}")
    if inp == "e":
        r = float(input("r = "))
        print(f"pole kola o promieniu {r} = {(PI)*r**2}")
    if inp == "f":
        a = float(input("a = "))
        h = float(input("h = "))
        print(f"pole rombu o wysokosci {h} i boku {a} = {a*h}")
    if inp == "g":
        a = float(input("a = "))
        h = float(input("h = "))
        print(f"pole rownolegloboku o boku {a} i wysokosci {h} = {a*h}")
    if inp == "h":
        a = float(input("a = "))
        print(f"pole trojkota rownobocznego o bokach {a} = {(a**2*PIERWIASTEK)/4}")
    if inp == "i":
        a = float(input("a = "))
        b = float(input("b = "))
        print(f"pole rombu o przekatnych {a} i {b} = {(a*b)/2}")
    if inp == "j":
        a = float(input("a = "))
        print(f"pole szesciokata foremnego o bokach {a} = {3*((a**2*PIERWIASTEK)/2)}")
#plaskie obwod
elif "b" == inp:
    print('''
    a - obwod kwadatu
    b - obwod prostokata
    c - obwod trojkata
    d - obwod trapezu
    e - obwod kola
    f - obwod rombu
    g - obwod rownolegloboku
    h - obwod trojkata rownobocznego
    i - obwod szesciokata foremnego
    ''')
    inp = input("? ")
    if inp == "a":
        a = float(input("a = "))
        print(f"obwod kwadratu o boku {a} = {4*a}")
    if inp == "b":
        a = float(input("a = "))
        b = float(input("b = "))
        print(f"obwod prostokata o bokach {a} i {b} = {a*b}")
    if inp == "c":
       a = float(input("a = "))
       b = float(input("b = "))
       c = float(input("c = ")) 
       print(f"obwod trojkata o bokach {a}, {b}, {c} = {a+b+c}")
    if inp == "d":
        a = float(input("a = "))
        b = float(input("b = "))
        c = float(input("c = "))
        d = float(input("d = "))
        print(f"obwod trapezu o bokach {a}, {b}, {c}, {d} = {a+b+c+d}")
    if inp == "e":
        r = float(input("r = "))
        print(f"pole kola o promieniu {r} = {2*PI*r}")
    if inp == "f":
        a = float(input("a = "))
        print(f"obwod rombu o boku {a} = {4*a}")
    if inp == "g":
        a = float(input("a = "))
        b = float(input("b = "))
        print(f"obwod rownolegloboku o bokach {a}, {b} = {2*a+2*b}")
    if inp == "h":
        a = float(input("a = "))
        print(f"obwod trojkata rownobocznego o bokach {a} = {3*a}")
    if inp == "i":
        a = float(input("a = "))
        print(f"obwod szesciokata foremnego o bokach {a} = {6*a}")
#bryly pola
elif "c" == inp:
    print('''
    a - pole szescianu
    b - pole prostoadloscian
    c - pole ostroslupa o podstawie kwadratu
    d - pole walca
    e - pole stożka
    f - pole kuli
    ''')
    inp = input("? ")
    if inp == "a":
        a = float(input("a = "))
        print(f"pole szecianu  o bokach {a} = {a**2*6}")  
    if inp == "b":
        a = float(input("a = "))
        b = float(input("b = "))
        c = float(input("c = "))
        print(f"pole prstopadloscianu o bokach {a}, {b}, {c} = {2*a*b+2*a*c+2*b*c}")
    if inp == "c":
       a = float(input("a = "))
       h = float(input("h = "))
       print(f"pole ostroslupa o bokach podstawy {a} i wysokosci sciany {h} = {a**2+4*(a*h)}")
    if inp == "d": 
        r = float(input("r = "))
        h = float(input("h = "))
        print(f"pole walca o promieniu {r} i wysokosci figury {h} = {2*PI*r**2+2*PI*r*h}")
    if inp == "e":
        r = float(input("r = "))
        h = float(input("h = "))
        l = math.sqrt(r**2+h**2)
        print(f"pole stożka o promieniu {r} i wysokosci {h} = {PI*r**2+PI*r*l}")
    if inp == "f":
        r = float(input("r = "))
        print(f"pole kuli o promieniu {r} = {4*PI*r**2}")
#objetosc bryl
elif inp == "d":
    print('''
    a - objetosc szescianu
    b - objetosc prostoadloscianu
    c - objetosc ostroslupa o podstawie kwadratu
    d - objetosc walca
    e - objetosc stożka
    f - objetosc kuli
    ''')
    inp = input("? ")
    if inp == "a":
        a = float(input("a = "))
        print(f"objetosc szescianu o bokach {a} = {a**3}")
    if inp == "b":
        a = float(input("a = "))
        b = float(input("b = "))
        c = float(input("c = "))
        print(f"objetosc prostopadłoscianu o bokach {a}, {b}, {c} = {a*b*c}")
    if inp == "c":
        a = float(input("a = "))
        h = float(input("h = "))
        print(f"objetosc ostroslupa o bokach {a} i wysokosci figury {h} = {(1/3)*a**2*h}")
    if inp == "d":
        r = float(input("r = "))
        h = float(input("h = "))
        print(f"objetosc walca o promieniu {r} i wysokosci figury {h} = {PI*r**2*h}")
    if inp == "e":
        r = float(input("r = "))
        h = float(input("h = "))
        print(f"objetosc stozka o promieniu {r} i wysokosci figury {h} = {(1/3)*PI*r**2*h}")
    if inp == "f":
        r = float(input("r = "))
        print(f"objetosc kuli o promieniu {r} = {(4/3)*PI*r**3}")
#pitagoras
elif inp == "e":
    a = float(input("a = "))
    b = float(input("b = "))
    c = float(input("c = "))
    d = a**2 + b**2
    e = c**2
    if d == e:
        print("Tak")
    else:
        print("Nie")
#kalkulator
elif inp == "f":
    l1 = float(input("Podaj pierwszą liczbę: "))
    l2 = float(input("Podaj drugą liczbę: "))
    dzialanie = input("Wybierz działanie (*, /, -, +, **): ")
    if dzialanie == "+":
        print(f"{l1}+{l2} = {l1+l2}")
    elif dzialanie == "-":
        print(f"{l1}-{l2} = {l1-l2}")
    elif dzialanie == "*":
        print(f"{l1}*{l2} = {l1*l2}")
    elif dzialanie == "/":
        if l2 != 0:
            if l1 != 0:
                print(f"{l1}/{l2} = {l1/l2}")
        elif l2 == 0:
            print("Nie można dzielić przez zero")
    elif dzialanie == "**":
        print(f"{l1}**{l2} = {l1**l2}")
    else:
	    print("Źle wpisane działanie")
    
#nie ma komendy
else:
    print("Nie ma takiej komendy")
