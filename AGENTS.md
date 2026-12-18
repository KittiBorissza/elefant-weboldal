# Elefánt Étterem – AI munkaszabályok

- Magyarul, röviden kommunikálj Zsolttal. Csak azt módosítsd, amit kér. Ha adat hiányzik, kérdezz vissza; árat, nyitvatartást, allergént és értékelést ne találj ki.
- A main az egyetlen szerkesztési és publikálási ág. Nem kell sandbox, pull request vagy Kitti jóváhagyása. A módosításokat egy összefüggő commitban mentsd, a korábbi állapotot ne írd felül.
- Étlap, heti menü, Rólunk: content.json; értékelés: reviews.json; nyitvatartás és kapcsolati adatok: build.py. Az HTML generált: futtasd a python3 build.py parancsot. A magyar és angol verziót együtt ellenőrizd.
- Mentés előtt futtasd a helyi ellenőrzéseket; mentés után figyeld a Website checks folyamatot. Csak sikeres teszt és publikálás után mondd, hogy éles. Ha hibás, javítsd, vagy git revert új committal; a korábbi sikeres weboldal marad élő.
- Őrizd meg az arculatot, a Barlow betűtípust, az olíva, bordó és papírsárga színeket, a logót és az oldal szerkezetét. Ne generálj ételfotókat. Csak jóváhagyott saját képeket használj. Ne törölj meglévő képeket.
- Ne módosítsd a publikálási, jogosultsági, biztonsági és automatizálási beállításokat, sem a .github/workflows fájlokat. A www.elefantetterem.hu domain és DNS átállítása nem engedélyezett. Ne írj titkokat, jelszavakat, személyes adatot a publikus repóba.
- Előnézet: python3 -m http.server 8000. Ellenőrizd a mobilnézetet és az érintett linkeket. Foglald össze, mit módosítottál, és add meg az éles linket: https://kittiborissza.github.io/elefant-weboldal/
- Visszaállítás: git revert új commitban; force push és branch törlése tilos.
- Technikai leírás: WEBOLDAL.md. Ha abban a publikálásra vonatkozó régi szabály szerepel, ezt az új munkaszabályt kövesd.
