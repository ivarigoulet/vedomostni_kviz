import tkinter as tk    #nacteni knihovny na tvorbu grafickeho rozhrani
import random

otazky = [              #[]znamenaji seznam otazek, {} ozancuje jeden slovik s jednu otazkou 
    {
        "kategorie": "Zeměpis",
        "obtiznost": "Lehká",
        "text": "Jaké je hlavní město České republiky?",
        "moznosti": ["Brno", "Praha", "Ostrava", "Plzeň"],
        "spravna": "Praha",
        "vysvetleni": "Praha je hlavním městem České republiky. Sídlí v ní prezident, vláda i Parlament."
    },
    {
        "kategorie": "Zeměpis",
        "obtiznost": "Lehká",
        "text": "Který oceán je největší?",
        "moznosti": ["Atlantský", "Indický", "Tichý", "Severní ledový"],
        "spravna": "Tichý",
        "vysvetleni": "Tichý oceán má ze všech oceánů největší rozlohu. Rozkládá se mezi Asií, Austrálií a Amerikou."
    }
]

otazky_pro_hru=[]
aktualni_otazka = 0
skore=0
pocet_otazek=0
otazka = otazky[aktualni_otazka]


def spustit_kviz():
    global aktualni_otazka, skore

    aktualni_otazka = 0
    skore = 0
    vybrana_odpoved.set("")
    tlacitko_znovu.pack_forget()

    nadpis.config(text="Nastavení kvízu")       #config upravuje vlastnost jiz vytvoreneho prvku
    tlacitko_start.pack_forget()                #schova tlacitko spustit kviz

    popisek_prezdivky.pack(pady=5)              #zobrazi popisek prezdivky
    vstup_prezdivky.pack(pady=5)                #zobrazi policko prezdivky
    vstup_prezdivky.focus_set()                 #presune kurzor do policka, uzivatel muze rovnou psat
    
    tlacitko_pokracovat.pack(pady=10)           #zobrazi tlacitko pokracovat


def potvrdit_prezdivku():
    prezdivka = vstup_prezdivky.get().strip()           #precte prezdivku a odstrani mezery

    if prezdivka == "":                                 #kontrola prezdivky
        nadpis.config(text="Nejdřív zadej přezdívku!")
    else:
        nadpis.config(text=f"Vítej ve hře, {prezdivka}!")

        popisek_prezdivky.pack_forget()                 #schova vsechny tlacitka/popisky
        vstup_prezdivky.pack_forget()
        tlacitko_pokracovat.pack_forget()

        popisek_kategorie.pack(pady=5)                  #zobrazeni seznamu na kategorii
        nabidka_kategorie.pack(pady=5)

        popisek_obtiznosti.pack(pady=(20, 5))           #zobrazeni seznamu na obtiznost
        nabidka_obtiznosti.pack(pady=5)

        popisek_poctu.pack(pady=(20, 5))                #zobrazeni poctu otazek
        vstup_poctu.pack(pady=5)

        tlacitko_zacit.pack(pady=15)

def potvrdit_nastaveni():
    global pocet_otazek, otazky_pro_hru, otazka

    try:
        pocet_otazek = int(vstup_poctu.get())
    except ValueError:
        nadpis.config(text="Počet otázek musí být celé číslo!")
        return

    kategorie = vybrana_kategorie.get()
    obtiznost = vybrana_obtiznost.get()

    otazky_pro_hru = []

    for polozka in otazky:                           #polozka je cely slovnik jedne otazky
        if polozka["kategorie"] == kategorie and polozka["obtiznost"] == obtiznost:
            otazky_pro_hru.append(polozka)           #prida cely slovnik do senamu otazky_pro_hru

    if not otazky_pro_hru:
        nadpis.config(text="Pro tento výběr zatím nejsou otázky.")
        return

    maximum = min(10, len(otazky_pro_hru))

    if not 1 <= pocet_otazek <= maximum:
        nadpis.config(text=f"Zadej počet otázek od 1 do {maximum}!")
        return


    otazky_pro_hru = random.sample(otazky_pro_hru, pocet_otazek)        #z vyfiltrovaneho seznamu vybere dany pocet otazek v nahodnem poradi
    otazka = otazky_pro_hru[0]


    popisek_kategorie.pack_forget()                 #odstraneni vsech tlacitek pred samotnymi otazkami 
    nabidka_kategorie.pack_forget()
    popisek_obtiznosti.pack_forget()
    nabidka_obtiznosti.pack_forget()
    popisek_poctu.pack_forget()
    vstup_poctu.pack_forget()
    tlacitko_zacit.pack_forget()

    nadpis.config(text="Otázka 1")

    popisek_otazky.config(text=otazka["text"])      #ze slovniku otazka vezme hodnotu pod klicem text
    popisek_otazky.pack(pady=15)

    for tlacitko, moznost in zip(tlacitka_odpovedi, otazka["moznosti"]):
        tlacitko.config(text=moznost, value=moznost, state="normal")
        tlacitko.pack(pady=5)

    tlacitko_potvrdit.config(state="normal")
    tlacitko_potvrdit.pack(pady=15)

def potvrdit_odpoved():
    global skore

    odpoved = vybrana_odpoved.get()                 #precte aktualni odpoved uzuvatele a ulozi ji do odpoved

    if odpoved == "":
        nadpis.config(text="Nejdřív vyber odpověď!")
        return

    if odpoved == otazka["spravna"]:
        nadpis.config(text="Správná odpověď!")
        skore+=1                                    #za jednu otazku jeden bod
    else:
        nadpis.config(text=f"Špatně! Správně je: {otazka['spravna']}")

    for tlacitko in tlacitka_odpovedi:              #vezme kazdy prepinac z tlacitka_odpovedi
        tlacitko.config(state="disabled")               #nastaveni neaktivniho stavu

    tlacitko_potvrdit.config(state="disabled")

    popisek_vysvetleni.config(text=otazka["vysvetleni"])
    popisek_vysvetleni.pack(pady=10)

    tlacitko_dalsi.pack(pady=10)

def dalsi_otazka():
    global aktualni_otazka, otazka                              #rika ze ve funkci chceme menit promenne ktere jsou vytvorene mimo funkci

    aktualni_otazka += 1                                        #zvysi index, z prvni otazky na druhou

    if aktualni_otazka >= pocet_otazek:                          
        prezdivka = vstup_prezdivky.get().strip()
        chybne = pocet_otazek - skore
        uspesnost = skore / pocet_otazek

        nadpis.config(
            text=f"{prezdivka}, kvíz dokončen!\n"
                 f"Správně: {skore} | Chybně: {chybne}\n"
                 f"Úspěšnost: {uspesnost:.0%}\n"                #zobraezi podil procenta bez desetinnych mist
                 f"Skóre: {skore} z {pocet_otazek}"
        )

        popisek_otazky.pack_forget()
        popisek_vysvetleni.pack_forget()

        for tlacitko in tlacitka_odpovedi:
            tlacitko.pack_forget()

        tlacitko_potvrdit.pack_forget()
        tlacitko_dalsi.pack_forget()
        tlacitko_znovu.pack(pady=10)                        #zobrazeni tlacitka na hrani znovu
        return

    otazka = otazky_pro_hru[aktualni_otazka]                 #do otazka se ulozi dalsi slovnik   

    nadpis.config(text=f"Otázka {aktualni_otazka + 1}")
    popisek_otazky.config(text=otazka["text"])

    vybrana_odpoved.set("")                                 #vymaze predchozi vyber
    popisek_vysvetleni.pack_forget()
    tlacitko_dalsi.pack_forget()

    for tlacitko, moznost in zip(tlacitka_odpovedi, otazka["moznosti"]):                #meni puvodni tlacitka a pomoci zip spopuje odpoved s tlacitkem 
        tlacitko.config(
            text=moznost,
            value=moznost,
            state="normal"                                  #znovu zapnuti tlacitka po jeho vypnuti (disabled)
        )

    tlacitko_potvrdit.config(state="normal")



okno = tk.Tk()                  #vytvori hlavni okno, ulozi do promenne okno
okno.title("Kvízová hra")       #nastaveni nazvzu v horni liste
okno.geometry("600x600")        #sirka a vyska

nadpis = tk.Label(okno, text="KVÍZOVÁ HRA", font=("Arial", 24))
nadpis.pack(pady=30)        #pridani nadpisu, pady urcuji misto pred a za nadpisem

tlacitko_start = tk.Button(
    okno,
    text="Spustit kvíz",
    command=spustit_kviz
)
tlacitko_start.pack(pady=10)

tlacitko_konec = tk.Button(okno, text="Ukončit", command=okno.destroy)      #command po kliknuti okno zavre
tlacitko_konec.pack(pady=10)            #zobrazeni tlacitka konec

popisek_prezdivky = tk.Label(okno, text="Zadej svou přezdívku:")
vstup_prezdivky = tk.Entry(okno)        #vytvoreni okna do ktereho muze uzivatel psat 

tlacitko_pokracovat = tk.Button(
    okno,
    text="Pokračovat",
    command=potvrdit_prezdivku
)

popisek_kategorie = tk.Label(okno, text="Vyber kategorii:")

vybrana_kategorie = tk.StringVar(okno, value="Zeměpis")         #specialni promenna ktera uchovava text a je propojena s grafickym prvkem

nabidka_kategorie = tk.OptionMenu(                              #rozbalovaci nabidka, vyber ulozi do vybrana_kategorie
    okno,
    vybrana_kategorie,
    "Zeměpis",
    "Historie",
    "Filmy"
)

popisek_obtiznosti = tk.Label(okno, text="Vyber obtížnost:")

vybrana_obtiznost = tk.StringVar(okno, value="Lehká")            #specialni promenna ktera uchovava text a je propojena s grafickym prvkem

nabidka_obtiznosti = tk.OptionMenu(                              #rozbalovaci nabidka, vyber ulozi do vybrana_kategorie                             
    okno,
    vybrana_obtiznost,
    "Lehká",
    "Střední",
    "Těžká"
)

popisek_poctu = tk.Label(okno, text="Počet otázek:")

vstup_poctu = tk.Spinbox(                                       #spinbox je policko ktere muze uzivatel menit podle sipek nebo do nej psat
    okno,
    from_=1,
    to=10,
    width=5
)

tlacitko_zacit = tk.Button(
    okno,
    text="Začít kvíz",
    command=potvrdit_nastaveni
)

popisek_otazky = tk.Label(
    okno,
    text="",
    font=("Arial", 16),
    wraplength=500
)

vybrana_odpoved = tk.StringVar(okno, value="")          #uchovava odpoved, ze zacatku je prazdna 

tlacitka_odpovedi = []                                  #vytvori prazdny seznam kam se pak ulozi prepinace

for moznost in otazka["moznosti"]:                      #cyklus ktery postupne prochazi jednotlive moznosti ze slovniku otazka
    tlacitko = tk.Radiobutton(                          #vytvori se tlacitko
        okno,           
        text=moznost,                                   #urcuje text ktery bude vedle tlacitek
        variable=vybrana_odpoved,                       #urcuje kam se vybrana odpoved ulozi
        value=moznost                                   #urcuje jaka odpoved se ulozi do vybrana_odpoved
    )
    tlacitka_odpovedi.append(tlacitko)                  #pridani vsech aktualnich moznosti do tlacitka_odpovedi

tlacitko_potvrdit = tk.Button(                          #tlacitko pro potvrezni odpovedi
    okno,
    text="Potvrdit odpověď",
    command=potvrdit_odpoved
)

popisek_vysvetleni = tk.Label(                          #vytvori vysvetleni po zadani odpovedi
    okno,
    text="",
    font=("Arial", 12),
    wraplength=500                                      #zalomeni delsiho textu do vice radku
)

tlacitko_dalsi = tk.Button(
    okno,
    text="Další otázka",
    command=dalsi_otazka
)

tlacitko_znovu = tk.Button(                             #tlacitko pro hrani hry znovu
    okno,
    text="Hrát znovu",
    command=spustit_kviz
)


okno.mainloop()         #spusti zpracovani (klikani, psani) a udrzuje okno otevrene


