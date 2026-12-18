# Elefánt Étterem – AI munkaszabályok

- Magyarul, röviden kommunikálj Zsolttal. Csak azt módosítsd, amit kér. Ha adat hiányzik, kérdezz vissza; árat, nyitvatartást, allergént és értékelést ne találj ki.
- Minden módosítást tesztágon (sandbox vagy külön branch a main aktuális állapotából) készíts. A main az ellenőrzött, publikált ág. Ne pusholj közvetlenül mainre, ne force pusholj, ne törölj branchet, ne merge-elj saját magad.
- Előnézet és ellenőrzés után nyiss pull requestet a main felé. Kitti jóváhagyása szükséges. A www.elefantetterem.hu domain és DNS átállítása egyelőre nem engedélyezett.
- Étlap, heti menü, Rólunk: content.json; értékelés: reviews.json; nyitvatartás és kapcsolati adatok: build.py. Az HTML generált: futtasd a python3 build.py parancsot. A magyar és angol verziót együtt ellenőrizd.
- Őrizd meg az arculatot, a Barlow betűtípust, az olíva, bordó és papírsárga színeket, a logót és az oldal szerkezetét. Ne generálj ételfotókat. Csak jóváhagyott saját képeket használj. Ne törölj meglévő képeket.
- Ne módosítsd a publikálási, jogosultsági, biztonsági és automatizálási beállításokat. Ne írj titkokat, jelszavakat, személyes adatot a publikus repóba.
- Előnézet: python3 -m http.server 8000. Ellenőrizd a mobilnézetet és az összes érintett linket. A változtatásokat, teszteket és az esetleges hibákat foglald össze.
- Visszaállítás: hibás nyitott PR-t zárj be; már összevont hibás változtatást git revert vagy GitHub Revert segítségével, új PR-ben állíts vissza. Ne írj felül verziótörténetet.
- A technikai leírást lásd: WEBOLDAL.md.
