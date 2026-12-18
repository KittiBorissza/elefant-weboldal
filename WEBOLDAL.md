# Elefánt Étterem és Kávézó — weboldal (v2)

Statikus, magyar/angol, mobilbarát weboldal. A design a 2026. december 4-i arculati kézikönyvre épül: Barlow, olíva (#6B6C5A), papírsárga (#F4F0E5). A logó és a számozott helyszínfotók a korábbi Elefánt-weboldalról származnak. A decemberi fotókat Bitó Marietta készítette. A fényfüzéres bejárat a DSC_9373, az ablak a DSC_9374, a kétszemélyes asztal a DSC_9383, az akvárium a DSC_9478. A DSC_9549 fotón a pipacsos étlap helyére a téli borító mintája került AI-képszerkesztéssel. A Drive-on lévő eredetik változatlanok.

A fejléc képpárjait a `build.py` fájlban a `picture_names` lista tartalmazza. A sorokban a széles, majd az álló nézethez tartozó fájlnév és a képleírás szerepel. A kivágást a `style.css` fájl `object-position` értékei szabályozzák. A fényfüzéres bejárat a Kapcsolat oldalon is szerepel.

A főoldal forgatható ételgalériájában öt kép a decemberi HD-csomagból származik. A szarvaspörkölt, a lazacfilé, a túrógombóc és a mákos guba felülnézeti képei a régi kedvencekről készült lemezjátszós videó képkockái. A build.py gallery listája köti a képeket az étlap tételeihez.

## Frissítés
- Az étlap, a heti menü, az időszak, a menüidő és a Rólunk tartalma a `content.json` fájlban módosítható.
- Futtasd: `python3 build.py`. A kész HTML-oldalakat a script újragenerálja, így a magyar és angol változat együtt frissül.
- Nyitvatartás, navigációs címkék, kapcsolat, jogi oldalak: `build.py`.
- CSS: `style.css`; interakciók: `site.js`.
- A `index.html` a kezdőlap. Minden belső útvonal relatív; GitHub Pages mappás URL alatt is működik.

## Forrás és ellenőrzés
- 2026. december 16-án letöltött magyar honlap tartalma; az aktuális december 14–18-i heti menü dátuma és sorrendje a közös Drive-dokumentum alapján.
- Az angol étlap elavult volt (pizzák stb.), ezért az aktuális magyar étlap angol fordítását használtuk, nem a régi tételeket. Az angol fordítás szakmai ellenőrzést igényel.
- Nyitvatartás: a friss magyar főoldal/kapcsolat adatai. Ünnepi kivételek egyeztetendők.
- A régi impresszum és adatkezelési tájékoztató szövege megmaradt. A tárhelyszolgáltatói adatokat a domain átállása előtt frissíteni kell; az adatkezelési dokumentum a régi honlapon is hiányos.
- A régi URL-ekhez (pl. /hu/etlap) átirányításokat kell készíteni az éles domainváltás előtt.
- A Rólunk galériájában 18 régi helyszín- és italfotó, illetve 10 decemberi kép szerepel. A régi galéria ételfotói kimaradtak. A decemberi asztalképek a DSC_9499 és a DSC_9506. A lapozható sor képlistája a `build.py` fájlban az `album` változóban van.
- Jelenleg nincs online foglalás, feliratkozási űrlap, analitika vagy nyomkövető süti. A Wolt hangsúlyos, Foodora megmarad.

## Következő lépések
Kitti és Zsolt visszajelzése, a jogi és technikai adatok egyeztetése. A meglévő domain és éles honlap érintetlen marad.

## Vendégértékelések és kapcsolat

A `reviews.json` a két adatlapot, a véleményíró linkeket, a kézzel ellenőrzött átlagokat és a kiválasztott vendégvélemények részleteit tartalmazza. A Google-adatokhoz a Wanderlog Google-összesítését, a Tripadvisorhoz az étterem saját adatlapját használtuk. A források a `source` mezőkben vannak. A darabszámok és az átlagok kézi frissítésekor a `checked` dátumot is módosítsd, majd futtasd a `python3 build.py` parancsot. A vendégek nevére, a szövegre és a dátumra az egyedi bejegyzés a forrás. A fordításokat az `original` nyelvlista alapján jelöli az oldal.

A Google-helyazonosítót és a navigációs hivatkozásokat a `build.py` tartalmazza. Telefonszám, cím vagy e-mail változásakor a letölthető `elefant.vcf` névjegyet is frissíteni kell.
