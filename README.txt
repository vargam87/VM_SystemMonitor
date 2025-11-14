VM_IKUNZH System Monitor

- Név:		Varga Miklós  
- Neptun kód: 	IKUNZH  
- Tantárgy: 	Szkript nyelvek – Python  
- Oktató: 	Adamcsik János


A program egy egyszerű rendszerfigyelő (system monitor) alkalmazás, amely grafikus felületen jeleníti meg a számítógép erőforrásainak kihasználtságát.

A fő funkciók:

- CPU kihasználtság (%) kijelzése  
- Memóriahasználat (%) kijelzése  
- Lemezhasználat (%) kijelzése  
- A CPU és a memória használatának grafikonos megjelenítése az idő függvényében  
- 5 másodpercenként automatikus frissítés / manuális frissítés
- Az aktuális értékek naplózása (`system_log.txt`) fájlba   (2025-11-14 10:58:44 | CPU: 6.6% | Memória: 42.8% | Lemez: 52.2%)

A grafikus felület **tkinter**-rel készült, a grafikonokhoz **matplotlib** került felhasználásra.  
A rendszer erőforrásainak lekérdezéséhez a bemutatandó modul a **psutil**.


Modulok és a modulokban használt függvények

1. Beépített/standard modulok:

	 `datetime`

		- `datetime.datetime.now()` – aktuális idő lekérdezése  
		- `strftime()` – idő formázása logoláshoz  

	 `tkinter` és `tkinter.messagebox`

		- `tk.Tk()` – fő ablak  
		- `tk.Label()` – kiírt szövegek (CPU, memória, lemez)  
		- `tk.Button()` – gombok (Frissítés, Mentés logba)  
		- `pack()` – elrendezés  
		- `root.after()` – időzített automatikus frissítés  
		- `messagebox.showinfo()` – információs üzenetek  



2. Külső modul:

	`psutil`

	A program három függvényt használja:

		- `psutil.cpu_percent()` – CPU kihasználtság lekérése  
		- `psutil.virtual_memory()` – memória használat  
		- `psutil.disk_usage('/')` – lemezhasználat  

	Ezek a függvények a saját modulon (`vm_sysutils.py`) keresztül kerülnek felhasználásra.



3. Egyéb külső modulok:

	 `matplotlib.pyplot`

		- `plt.subplots()` – több grafikon létrehozása  
		- `plot()` – CPU és memória adatok kirajzolása  
		- Tengelyek, címek, jelmagyarázat beállításai  

	 `FigureCanvasTkAgg`

		- A matplotlib grafikon beágyazása a tkinter ablakba  
		- `canvas.draw()` – grafikon frissítése  



4. Saját modul – `vm_sysutils.py`

	A feladat szerint a saját modul, osztály vagy függvény nevében szerepelnie kell a hallgató monogramjának.  
	Ez itt teljesül: **vm** = *Varga Miklós*.

	A modul saját függvényei:

		- `vm_get_cpu_usage()`  
		- `vm_get_memory_usage()`  
		- `vm_get_disk_usage()`  

	Mindhárom a psutil megfelelő függvényeire épül.



Osztály – `VMSystemMonitor`

	A fő alkalmazás logikáját tartalmazza.

	Fő komponensek:

		- Feliratok (CPU, memória, lemez kijelzés)  
		- Frissítés gomb  
		- Log mentése gomb  
		- Matplotlib grafikon  
		- Időzített frissítés (5 másodperc)  

Fontosabb metódusok:

		- `__init__()` – GUI felépítése és inicializálás  
		- `update_stats()` – adatok lekérése és grafikon frissítése  
		- `vm_save_log()` – értékek mentése fájlba  
		- `auto_update()` – folyamatos frissítési ciklus  


Program felépítése:

		- Indítás: **main.py**  
		- Alapablak változó: `root`  
		- Programnév objektum: `app = VMSystemMonitor(root)`  



