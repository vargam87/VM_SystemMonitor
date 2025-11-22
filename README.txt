VM_IKUNZH System Monitor

Név: Varga Miklós
Neptun: IKUNZH
Tantárgy: Szkript nyelvek – Python

Ez a program egy egyszerű rendszerfigyelő alkalmazás, ami megmutatja a számítógép aktuális erőforrás-használatát. 
A célom az volt, hogy egy grafikus felületen lehessen látni a CPU, a memória és a lemez kihasználtságát, és ezek változását idővel követni lehessen és naplózni is tudja az adatokat.

A program tudja:

		CPU használat kijelzése (%)

		Memória használat kijelzése (%)

		Lemezhasználat kijelzése (%)

		CPU és memória grafikonon megjelenítése

		automatikus frissítés 5 másodpercenként

		kézi frissítés gombbal

		az aktuális értékek mentése egy system_log.txt fájlba

A grafikus felületet a tkinter modul segítségével készítettem, a grafikonokat pedig a matplotlib rajzolja ki.
A rendszerinformációk lekéréséhez a psutil modult használom.

Program felépítése

	A feladat szerint a programot modulokra bontottam:

		main.py – innen indul a program, itt csak a fő ablakot hozom létre és elindítom az alkalmazást

		vm_monitor.py – itt található az osztály, ami a teljes grafikus felületet és működést kezeli

		vm_sysutils.py – saját modul, ami a rendszeradatokat kérdezi le (CPU, memória, lemez)

	A saját modul neve tartalmazza a monogramomat: vm (Varga Miklós).

Fő működés

	A main.py létrehozza a Tkinter ablakot, példányosítja a VMSystemMonitor osztályt, majd elindítja a programot.
	
	A VMSystemMonitor osztály:

		megrajzolja a felületet

		lekéri az adatokat a vm_sysutils modulból

		frissíti a kiírást és a grafikont

		eltárolja az értékeket logolás esetén

		Az automatikus frissítés 5 másodpercenként történik.


