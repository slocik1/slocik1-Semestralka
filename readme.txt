Správca osobných financií

Táto semestrálna práca sa zaoberá vytvorením aplikácie na správu osobných financií. Jej cieľom je
zlepšenie prehľadu nad transakciami, ktoré každodenne vykonávame. Slúži ako pripomienka koľko 
míňame, ale aj na to, koľko si môžeme dovoliť míňať.

############################################################################################################

Aplikácia sa spúšťa pomocou main.exe v subore dist. Otvorí sa nám okno "Správca osobných financií".
V okne hneď uvidíme záznamy z našich transakcií v tabuľke, ktorá má 6 stĺpcov:
    ID
    Typ
    Suma
    Kategoria
    Datum
    Poznamka
Na každý záznam môžeme kliknúť a pomocou tlačidla "Vymazať vybraný záznam" ho vymazať. Taktiež sa
dajú dvoj-klikom upraviť jeho špecifikácie.

#Filtre
Záznamy sa dajú filtrovať podľa typu, kategórie, mesiaca a roku. Po výbere filtrov sa samostatné filtrovanie
spustí tlačidlom "Filtrovať". Keď chceme filtre vypnúť, tlačidlo "Reset" vypne filtre a nastaví kolonky 
filtrov na všeobecné nastavenia.

#Ovládacie prvky
Nad filtrami sa nachádzajú štyri tlačidlá, "Pridať záznam", "Štatistika", "Graf výdavkov" a "Ukončiť".
"Pridať záznam" otvorí nové okno, v ktorom si zapíšeme údaje o našom novom zázname a uložíme ho do databázy.
"Štatistika" nám vráti sumu príjmov, výdavkov a aj ich rozdiel zo záznamov, ktoré máme práve vyfiltrované.
"Graf výdavkov" otvorí nové okno s grafom výdavkov zo záznamov, ktoré máme práve vyfiltrované.
"Ukončiť" zavrie aplikáciu.

#Status bar
Na spodku hlavného okna je status bar, ktorý napíše akú činnosť sme vykonali naposledy.

############################################################################################################