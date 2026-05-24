import math
import random
import turtle


GRANICA = 250
KOSZT_RUCHU = 8
MIN_DYSTANS_OD_STARTU = 100
ZASIEG_INTERAKCJI = 30 

def losuj_bezpieczna_pozycje(start_x, start_y, min_dist, zajete_pozycje=None):
    """Losuje pozycję, zachowując dystans od startu oraz innych wylosowanych już punktów."""
    if zajete_pozycje is None:
        zajete_pozycje = []
        
    while True:
        rx = random.randint(-GRANICA + 60, GRANICA - 60)
        ry = random.randint(-GRANICA + 60, GRANICA - 60)
        
        dist_start = math.sqrt((rx - start_x)**2 + (ry - start_y)**2)
        if dist_start < min_dist:
            continue
            
        
        kolizja = False
        for px, py in zajete_pozycje:
            dist_inne = math.sqrt((rx - px)**2 + (ry - py)**2)
            if dist_inne < 45:
                kolizja = True
                break
                
        if not kolizja:
            return rx, ry

def rysuj_dekoracje(t, cel):
    """Rysuje statyczne tło: granice, skalę na osiach, kompas oraz cel."""
    t.clear()
    
    t.penup()
    t.goto(-GRANICA, -GRANICA)
    t.pendown()
    t.color("red")
    for _ in range(4):
        t.forward(GRANICA * 2)
        t.left(90)
    
    t.penup()
    t.color("gray")
    for i in range(-GRANICA, GRANICA + 1, 50):
        t.goto(i, -GRANICA - 20)
        t.write(str(i), align="center", font=("Arial", 8, "normal"))
        t.goto(-GRANICA - 30, i - 5)
        t.write(str(i), align="right", font=("Arial", 8, "normal"))

    kx, ky = GRANICA + 60, -GRANICA + 50
    t.penup()
    t.goto(kx, ky - 40)
    t.pendown()
    t.color("black")
    t.circle(40)
    t.penup()
    t.goto(kx + 45, ky - 7); t.write("0°", font=("Arial", 7, "bold"))
    t.goto(kx - 5, ky + 42); t.write("90°", font=("Arial", 7, "bold"))
    t.goto(kx - 55, ky - 7); t.write("180°", font=("Arial", 7, "bold"))
    t.goto(kx - 10, ky - 58); t.write("270°", font=("Arial", 7, "bold"))
    t.goto(kx, ky + 50); t.write("KOMPAS", align="center", font=("Arial", 8, "italic"))

    t.penup()
    t.goto(cel[0], cel[1])
    t.dot(30, "black")
    t.goto(cel[0], cel[1] - 25)
    t.write("KOMIN (CEL)", align="center", font=("Arial", 10, "bold"))

def rysuj_elementy(t, elementy):
    """Rysuje dynamiczne elementy (bonusy, przeszkody). Czyści poprzednie!"""
    t.clear()
    for el in elementy:
        t.penup()
        t.goto(el['x'], el['y'])
        kolor = "blue" if el['typ'] == "bonus" else "orange"
        t.dot(15, kolor)
        t.goto(el['x'], el['y'] - 15)
        t.write(f"{el['nazwa']}", align="center", font=("Arial", 8, "normal"))

def rysuj_legende(t):
    """Rysuje legendę z prawej strony ekranu, bezpiecznie za mapą i kompasem."""
    t.clear()
    x_base = 330
    
    t.penup()
    t.goto(x_base, 200)
    t.pendown()
    t.color("black")
    t.write("LEGENDA", font=("Arial", 12, "bold"))
    
    t.penup()
    t.goto(x_base, 160)
    t.dot(15, "blue")
    t.goto(x_base + 15, 153)
    t.write("BONUSY:", font=("Arial", 10, "bold"))
    t.goto(x_base + 15, 133)
    t.write("- Magiczne Sanie (+50 ciastek)", font=("Arial", 9, "normal"))
    t.goto(x_base + 15, 113)
    t.write("- Gorące Kakao (+30 ciastek)", font=("Arial", 9, "normal"))
    
    t.goto(x_base, 70)
    t.dot(15, "orange")
    t.goto(x_base + 15, 63)
    t.write("PRZESZKODY:", font=("Arial", 10, "bold"))
    t.goto(x_base + 15, 43)
    t.write("- Zaspa Śnieżna (-30 ciastek)", font=("Arial", 9, "normal"))
    t.goto(x_base + 15, 23)
    t.write("- Wąski Komin (Spowolnienie", font=("Arial", 9, "normal"))
    t.goto(x_base + 23, 5)
    t.write("na 1 ruch - dystans o połowę)", font=("Arial", 9, "normal"))

def przygotuj_wizualizacje(cel, elementy, start_x, start_y):
    s = turtle.Screen()
    s.clear()
    s.setup(950, 700)
    s.title("Misja Elfa: Nawigacja na Biegunie")
    s.tracer(0) 

    s.register_shape("elf_shape", ((-10, -5), (10, -5), (0, 15)))

    t_bg = turtle.Turtle()
    t_bg.hideturtle()
    t_bg.speed(0)
    rysuj_dekoracje(t_bg, cel)
    
    t_legenda = turtle.Turtle()
    t_legenda.hideturtle()
    t_legenda.speed(0)
    rysuj_legende(t_legenda)

    t_items = turtle.Turtle()
    t_items.hideturtle()
    t_items.speed(0)
    rysuj_elementy(t_items, elementy)
    
    stats_t = turtle.Turtle()
    stats_t.hideturtle()
    stats_t.penup()
    stats_t.goto(-GRANICA, GRANICA + 10)
    
    elf = turtle.Turtle()
    elf.shape("elf_shape")
    elf.color("green")
    elf.penup()
    elf.goto(start_x, start_y)
    
    s.update()
    return s, elf, stats_t, t_items

def odswiez_licznik(stats_t, ciastka, krok):
    stats_t.clear()
    stats_t.color("darkgreen")
    stats_t.write(f"Krok: {krok} | Zapas ciastek: {ciastka}", font=("Arial", 14, "bold"))

def symulacja():
    print("\n" + "="*50)
    print(" PANEL KONTROLNY ELFA - WEJŚCIE")
    print("="*50)
    nazwa = input("Imię Elfa [Kleofans]: ").strip() or "Kleofans"
    
    while True:
        try:
            start_x_input = input("Start X (-200 do 200) [0]: ").strip()
            start_x = int(start_x_input) if start_x_input else 0
            if -200 <= start_x <= 200: break
            print("❌ Błąd: Wartość X musi być w przedziale od -200 do 200!")
        except ValueError:
            print("❌ Błąd: Podaj liczbę całkowitą!")

    while True:
        try:
            start_y_input = input("Start Y (-200 do 200) [0]: ").strip()
            start_y = int(start_y_input) if start_y_input else 0
            if -200 <= start_y <= 200: break
            print("❌ Błąd: Wartość Y musi być w przedziale od -200 do 200!")
        except ValueError:
            print("❌ Błąd: Podaj liczbę całkowitą!")

    while True:
        try:
            kat_input = input("Startowy kąt (0-360) [90]: ").strip()
            kat = int(kat_input) if kat_input else 90
            if 0 <= kat <= 360: break
            print("❌ Błąd: Kąt musi być w przedziale od 0 do 360 stopni!")
        except ValueError:
            print("❌ Błąd: Podaj liczbę całkowitą!")

    while True:
        try:
            ciastka_input = input("Liczba ciastek (1-200) [200]: ").strip()
            ciastka = int(ciastka_input) if ciastka_input else 200
            if 1 <= ciastka <= 200: break
            print("❌ Błąd: Liczba ciastek musi być w przedziale od 0 do 200!")
        except ValueError:
            print("❌ Błąd: Podaj liczbę całkowitą!")
    
    dane = {"nazwa": nazwa, "x": start_x, "y": start_y, "kat": kat, "ciastka": ciastka, "spowolniony": False}
    
    cel_x, cel_y = losuj_bezpieczna_pozycje(start_x, start_y, 180)
    dane['cel'] = (cel_x, cel_y)
    zajete_punkty = [(cel_x, cel_y)]
    
    elementy = [
        {"nazwa": "Magiczne Sanie", "typ": "bonus", "wartosc": 50},
        {"nazwa": "Zaspa Śnieżna", "typ": "przeszkoda", "wartosc": -30},
        {"nazwa": "Gorące Kakao", "typ": "bonus", "wartosc": 30},
        {"nazwa": "Wąski Komin", "typ": "przeszkoda", "wartosc": 0, "efekt": "spowolnienie"}
    ]
    
    for el in elementy:
        ex, ey = losuj_bezpieczna_pozycje(start_x, start_y, MIN_DYSTANS_OD_STARTU, zajete_punkty)
        el['x'], el['y'] = ex, ey
        zajete_punkty.append((ex, ey))

    screen, t_elf, stats_t, t_items = przygotuj_wizualizacje(dane['cel'], elementy, start_x, start_y)
    
    krok = 0
    historia_spotkan = []

    print(f"\n>>> MISJA ROZPOCZĘTA! Cel: Komin na ({cel_x}, {cel_y}) <<<")

    while True:
        krok += 1
        x_p, y_p = dane['x'], dane['y']
        c_p = dane['ciastka']
        k_p = dane['kat']
        odswiez_licznik(stats_t, c_p, krok)

        dist_do_celu = math.sqrt((x_p - dane['cel'][0])**2 + (y_p - dane['cel'][1])**2)

        print("\n" + "="*45)
        print(f" 🛷 KROK {krok} | ELF {dane['nazwa'].upper()} 🛷")
        print("="*45)
        print(f"📍 Pozycja: ({x_p}, {y_p})")
        print(f"🎯 Odległość do komina: {dist_do_celu:.1f}")
        print(f"🧭 Aktualny kurs: {k_p}°")
        print(f"🍪 Stan ciastek: {c_p}")
        if dane['spowolniony']:
            print("⚠️ STATUS: SPOWOLNIONY! Twój ruch będzie o połowę krótszy.")
        print("-" * 45)
        print("1. Idź prosto (zachowaj kurs)")
        print("2. Zmień kąt")
        print("3. Magia Świąt (Autopilot skierowany na cel)")
        
        while True:
            wybor = input("\nTwój wybór (1/2/3): ").strip()
            if wybor in ["1", "2", "3"]:
                break
            print("❌ Nieznana komenda! Proszę wpisać 1, 2 lub 3.")

        if wybor == "2":
            while True:
                try:
                    nowy_kat_input = input("Podaj nowy kąt (0-359): ").strip()
                    dane['kat'] = int(nowy_kat_input) if nowy_kat_input else dane['kat']
                    if 0 <= dane['kat'] < 360: break
                    print("❌ Kąt musi być z zakresu 0-359!")
                except ValueError:
                    print("❌ Podaj poprawną liczbę!")
            akcja_opis = f"Ręczna zmiana kursu na {dane['kat']}°"
        elif wybor == "3":
            dx, dy = dane['cel'][0] - dane['x'], dane['cel'][1] - dane['y']
            dane['kat'] = int(math.degrees(math.atan2(dy, dx)))
            if dane['kat'] < 0: dane['kat'] += 360
            akcja_opis = f"Autopilot wyrównał lot na kąt {dane['kat']}°"
        else:
            akcja_opis = "Marsz prosto bez zmiany kursu"

        predkosc = 20 if dane['spowolniony'] else 40
        dane['spowolniony'] = False 
        
        dane['x'] += int(predkosc * math.cos(math.radians(dane['kat'])))
        dane['y'] += int(predkosc * math.sin(math.radians(dane['kat'])))
        dane['ciastka'] -= KOSZT_RUCHU
        
        zdarzenie_info = "Brak specjalnych wydarzeń na trasie."
        powiadomienie_specjalne = None 

        if random.random() < 0.2:
            zmiana = random.choice([-20, 15])
            dane['ciastka'] += zmiana
            zdarzenie_info = f"{'ZAMIEĆ ŚNIEŻNA!' if zmiana < 0 else 'ŚWIĄTECZNA NIESPODZIANKA!'} Pogoda zmieniła zapas ciastek o {zmiana}."

        zebrano_cos = False
        for el in elementy[:]:
            dist = math.sqrt((dane['x']-el['x'])**2 + (dane['y']-el['y'])**2)
            if dist < ZASIEG_INTERAKCJI:
                dane['ciastka'] += el['wartosc']
                historia_spotkan.append(el['nazwa'])
                elementy.remove(el)
                zebrano_cos = True
                
                if el['typ'] == "bonus":
                    powiadomienie_specjalne = f"⭐⭐⭐ ZDOBYTO BONUS: {el['nazwa'].upper()} (+{el['wartosc']} ciastek)! ⭐⭐⭐"
                else:
                    if el.get('efekt') == 'spowolnienie':
                        dane['spowolniony'] = True
                        powiadomienie_specjalne = f"🧱⚠️ WPADŁEŚ W WĄSKI KOMIN! Twój następny ruch będzie o połowę krótszy! ⚠️🧱"
                    else:
                        powiadomienie_specjalne = f"⚠️❄️ TRAFIONO NA PRZESZKODĘ: {el['nazwa'].upper()} ({el['wartosc']} ciastek)! ❄️⚠️"
                break
        
        if zebrano_cos:
            rysuj_elementy(t_items, elementy)

        t_elf.setheading(dane['kat'])
        t_elf.pendown()
        t_elf.goto(dane['x'], dane['y'])
        screen.update()

        print("\n" + "."*45)
        print("📋 WYNIK RUCHU:")
        print(f"Wykonano: {akcja_opis} (pokonano dystans: {predkosc})")
        
        if zdarzenie_info != "Brak specjalnych wydarzeń na trasie.":
            print(f"Losowe wydarzenie: {zdarzenie_info}")
            
        if powiadomienie_specjalne:
            print(powiadomienie_specjalne)
            
        print("."*45)

        dist_cel = math.sqrt((dane['x']-dane['cel'][0])**2 + (dane['y']-dane['cel'][1])**2)
        if dist_cel < 35:
            res, msg = "SUKCES", "Prezent bezpiecznie trafił do komina!"
            break
        elif dane['ciastka'] <= 0:
            res, msg = "PORAŻKA", "Zabrakło ciastek na dalszą drogę!"
            break
        elif abs(dane['x']) > GRANICA or abs(dane['y']) > GRANICA:
            res, msg = "PORAŻKA", "Elf wypadł z wyznaczonego obszaru mapy!"
            break

    
    t_koniec = turtle.Turtle()
    t_koniec.hideturtle()
    t_koniec.penup()
    t_koniec.goto(0, 0) 
    if res == "SUKCES":
        t_koniec.color("lime green")
        t_koniec.write("WYGRANA!", align="center", font=("Arial", 48, "bold"))
    else:
        t_koniec.color("red")
        t_koniec.write("PRZEGRANA!", align="center", font=("Arial", 48, "bold"))
    screen.update()

    print("\n" + "!"*50)
    print(" KONIEC WYPRAWY - RAPORT FINALNY")
    print("!"*50)
    print(f"Elf: {dane['nazwa']}")
    print(f"Status: {res} ({msg})")
    print(f"Zebrane obiekty: {', '.join(historia_spotkan) if historia_spotkan else 'Brak'}")
    print(f"Ostateczny wynik: {max(0, dane['ciastka'] * 10)} pkt")
    print("="*50)
    
    turtle.done() if __name__ != "__main__" else None

if __name__ == "__main__":
    while True:
        symulacja()
        if input("\nPowtórzyć misję? (t/n): ").strip().lower() != 't': 
            break