# Elefánt Étterem és Kávézó

[Magyar főoldal](https://kittiborissza.github.io/elefant-weboldal/) · [English](https://kittiborissza.github.io/elefant-weboldal/en.html) · [Étlap](https://kittiborissza.github.io/elefant-weboldal/etlap.html) · [Heti menü](https://kittiborissza.github.io/elefant-weboldal/heti-menu.html)

A veszprémi Elefánt vendégei telefonról is megnézhetik, mit főznek a héten, mikor van nyitva az étterem, és honnan rendelhetnek. A magyar és az angol oldalak közös forrásból készülnek. Így egy árváltozásnál egy helyen lehet ellenőrizni az adatokat.

![Az Elefánt bejárata adventkor](bejarat-advent.webp)

## Mit szeretnél átírni?

| Tartalom | Szerkesztendő fájl |
| --- | --- |
| Étlap, heti ajánlat, bemutatkozás | [content.json](content.json) |
| Vendégértékelések | [reviews.json](reviews.json) |
| Nyitvatartás, elérhetőség és közös oldalelemek | [build.py](build.py) |
| Színek, betűk, mobilos elrendezés | [style.css](style.css) |
| Képek váltása és az interaktív étlap | [site.js](site.js) |

## Egy heti menü frissítése

1. A jóváhagyott menü alapján írd át a fogásokat, a dátumot és az árakat a forrásban. Ellenőrizd a nyelvi változatokat is.
2. A repó gyökeréből generáld újra az oldalakat. A kézzel módosított HTML-t a következő generálás felülírja.

```sh
python3 build.py
python3 -m http.server 8000 --bind 127.0.0.1
```

3. A [helyi heti menüben](http://127.0.0.1:8000/heti-menu.html) válts angolra, majd vissza. Ellenőrizd a pénznemet, a hosszú fogásneveket keskeny képernyőn és a Wolt-linket.

[Technikai útmutató](WEBOLDAL.md) · [Szerkesztési szabályok és visszaállítás](AGENTS.md)

Az átadott oldal a `main` ágról készül. Módosítás után ellenőrizd a **Website checks** eredményét és a publikált oldalt is.

---

Webdesign és megvalósítás · [Kitti Borissza](https://kitti.borissza.com/)  
Decemberi fotók · Bitó Marietta. A fotók és a márkaelemek az eredeti jogosultak anyagai.


## Rövid esettanulmány

- **Kiindulás:** Egy éttermi oldalnak egyszerre kell átadnia a hely hangulatát és gyors választ adnia arra, mit lehet enni, mikor van nyitva és honnan rendelhetünk.
- **Megoldás:** Kétnyelvű oldal közös tartalomforrással, heti menüvel, interaktív étlappal, Wolt-linkkel, saját helyszínfotókkal és olíva–bordó színvilággal.
- **Miért így?** A gyakran változó árak és ajánlatok könnyebben karbantarthatók, a vendég pedig könnyen megtalálja a konkrét információkat.
