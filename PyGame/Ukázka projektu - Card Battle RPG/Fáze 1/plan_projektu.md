# Plán projektu – Card Battle RPG (fáze 1)

## Rozložení složek

```
Fáze 1/
  main.py            hra (Pygame, hlavní menu, vytvoření hrdiny)
  story.py           úvodní příběh (les, bandita)
  settings.py        konstanty
  databaze/
    schema.sql       CREATE TABLE skripty + vzorová data
    database.py      funkce pro práci s DB
    er_diagram.md    ER diagram
    hra.db           vznikne po spuštění database.py
  webova_stranka/    HTML (index, pravidla, žebříček, login, registrace, autor) + style.css
  plan_projektu.md
```

## Spuštění

```
py -3.15 -m venv venv
.\venv\Scripts\python.exe -m pip install pygame-ce
.\venv\Scripts\python.exe -m pip install --no-deps pygame-menu pyperclip typing_extensions
.\venv\Scripts\python.exe main.py
```

`pygame-menu` se instaluje s `--no-deps`, aby si nestahoval klasický `pygame` (koliduje s `pygame-ce`).

## Datové toky (co – kde – kam – odkud)

```mermaid
flowchart LR
    H[Hra - Pygame] -- registrace, přihlášení, uložení postupu a skóre --> D[(SQLite hra.db)]
    D -- načtení postupu --> H
    W[Web - HTML] -- registrace, přihlášení --> D
    D -- žebříček, profil --> W
```

| Co | Odkud | Kam |
|----|-------|-----|
| Registrace / přihlášení | hra, web | tabulka `uzivatele` |
| Uložení postupu | hra | tabulka `postup` |
| Skóre po souboji | hra | tabulka `skore` |
| Žebříček | tabulka `skore` | web |

## Splněno ve fázi 1

- [x] Téma: karetní RPG
- [x] Datové toky (co – kde – kam – odkud)
- [x] ER diagram a CREATE TABLE skripty
- [x] Hlavní menu (nová hra, pokračovat, nastavení, konec) v Pygame, základní okno
- [x] Vytvoření hrdiny (zadání jména) a úvodní příběh
- [x] Struktura HTML souborů (6 stránek, jednotná navigace, 1 CSS) – domů, pravidla, žebříček, přihlášení, registrace, autor
- [x] Git repozitář
- [ ] Web zatím bez backendu (login a registrace přijdou ve fázi 2)

## Nad rámec fáze 1 – zbývá do dalších fází

- Fáze 2: pohyb a logika hry, ukládání skóre do DB, web čte z DB, login a registrace, SELECT dotazy (JOIN, WHERE, ORDER BY, GROUP BY, LIKE), min. 3 vzorové záznamy v každé tabulce, začátek manuálu
- Fáze 3: UPDATE/DELETE skripty, ověření BCNF, 2+ automatizované testy, vývojové diagramy na webu, screenshoty, soubory `dokumentace`, `manual`, `prezentace`, `prehled`
- Průběžně: min. 5 commitů na fázi (`feat:`, `fix:`, `docs:`, `update:`), komentáře u funkcí
