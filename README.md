# Elefánt Étterem és Kávézó

> **A hely, ahova jó megérkezni.**

Bilingual restaurant website and publishing workflow, designed to make the menu, weekly offers and key visitor information easy to find and maintain.

**[Weboldal / website ↗](https://kittiborissza.github.io/elefant-weboldal/)**

<img src="bejarat-advent.webp" alt="Elefánt Étterem bejárata" width="100%">

## A projekt

- Magyar és angol, mobilbarát felület a meglévő arculatra építve.
- Étlap, heti menü, házhozszállítás, kapcsolat és vendégértékelések.
- Saját éttermi fotókra épülő, interaktív galéria.
- Egységes, strukturált tartalomfrissítés: a két nyelv egy forrásból generálható.

## Szerkesztés

| Tartalom | Forrás |
| --- | --- |
| Étlap, heti menü, Rólunk | `content.json` |
| Vendégértékelések | `reviews.json` |
| Nyitvatartás, kapcsolat, oldalgenerálás | `build.py` |
| Arculat, interakciók | `style.css`, `site.js` |

```bash
python3 build.py
python3 -m http.server 8000
```

A generált HTML helyett a forrásfájlokat szerkeszd. Részletes technikai leírás: [WEBOLDAL.md](WEBOLDAL.md). Munkaszabályok és publikálás: [AGENTS.md](AGENTS.md).

Design és weboldal: **[Kitti Borissza](https://kitti.borissza.com)**. A fotók és a márkaelemek az eredeti jogosultak anyagai.
