-- Card Battle RPG - databáze (návrh herních dat)
-- Za běhu souboje se v paměti drží: ruka, lízací balíček, odhazovací balíček,
-- aktuální mana a efekty nepřátel. Do DB se ukládá jen trvalý stav.

PRAGMA foreign_keys = ON;

-- ============================================================
-- UŽIVATEL A HRÁČ
-- ============================================================

CREATE TABLE IF NOT EXISTS uzivatele (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    jmeno       TEXT NOT NULL UNIQUE,
    heslo_hash  TEXT NOT NULL,
    sul         TEXT NOT NULL,
    vytvoren    TEXT NOT NULL DEFAULT (datetime('now'))
);

-- Staty hráče (1:1 s uživatelem)
CREATE TABLE IF NOT EXISTS postup (
    uzivatel_id         INTEGER PRIMARY KEY,
    skore               INTEGER NOT NULL DEFAULT 0 CHECK (skore >= 0),
    hp                  INTEGER NOT NULL DEFAULT 50,
    max_hp              INTEGER NOT NULL DEFAULT 50,
    mana                INTEGER NOT NULL DEFAULT 5,
    rychlost            INTEGER NOT NULL DEFAULT 3,
    obrana              INTEGER NOT NULL DEFAULT 1,
    utok                INTEGER NOT NULL DEFAULT 3,
    level               INTEGER NOT NULL DEFAULT 1 CHECK (level >= 1),
    exp                 INTEGER NOT NULL DEFAULT 0 CHECK (exp >= 0),
    zlato               INTEGER NOT NULL DEFAULT 0 CHECK (zlato >= 0),
    max_karet_v_balicku INTEGER NOT NULL DEFAULT 10,
    max_karet_v_ruce    INTEGER NOT NULL DEFAULT 5,
    odpocinek           INTEGER NOT NULL DEFAULT 1 CHECK (odpocinek IN (0, 1)),
    aktualizovano       TEXT NOT NULL DEFAULT (datetime('now')),
    FOREIGN KEY (uzivatel_id) REFERENCES uzivatele(id) ON DELETE CASCADE
);

-- Historie skóre (žebříček na webu)
CREATE TABLE IF NOT EXISTS skore (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    uzivatel_id INTEGER NOT NULL,
    body        INTEGER NOT NULL CHECK (body >= 0),
    uroven      INTEGER NOT NULL DEFAULT 1,
    datum       TEXT NOT NULL DEFAULT (datetime('now')),
    FOREIGN KEY (uzivatel_id) REFERENCES uzivatele(id) ON DELETE CASCADE
);
CREATE INDEX IF NOT EXISTS idx_skore_body ON skore(body DESC);

-- ============================================================
-- NEGATIVNÍ EFEKTY (číselník)
-- ============================================================

CREATE TABLE IF NOT EXISTS efekty (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    nazev       TEXT NOT NULL UNIQUE,                              -- slow, poison, ...
    popis       TEXT NOT NULL,
    typ         TEXT NOT NULL CHECK (typ IN ('dot', 'stat_snizeni', 'ovladani')),
    hodnota     INTEGER NOT NULL DEFAULT 0                         -- poison 2 dmg/kolo, slow -1 rychlost
);

-- Aktivní efekty na hráči
CREATE TABLE IF NOT EXISTS hrac_efekty (
    uzivatel_id INTEGER NOT NULL,
    efekt_id    INTEGER NOT NULL,
    zbyva_kol   INTEGER NOT NULL CHECK (zbyva_kol > 0),
    PRIMARY KEY (uzivatel_id, efekt_id),
    FOREIGN KEY (uzivatel_id) REFERENCES uzivatele(id) ON DELETE CASCADE,
    FOREIGN KEY (efekt_id)    REFERENCES efekty(id)
);

-- ============================================================
-- KARTY
-- ============================================================

CREATE TABLE IF NOT EXISTS karty (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    nazev       TEXT NOT NULL UNIQUE,
    kategorie   TEXT NOT NULL CHECK (kategorie IN ('utok', 'obrana', 'leceni', 'podpora', 'kletba')),
    sila        INTEGER NOT NULL DEFAULT 1 CHECK (sila >= 0),      -- spotřeba many
    efekt_typ   TEXT NOT NULL CHECK (efekt_typ IN ('damage', 'block', 'heal', 'buff', 'debuff')),
    hodnota     INTEGER NOT NULL DEFAULT 0,                        -- např. 3 dmg, 10 hp
    efekt_id    INTEGER,                                           -- volitelně: aplikuje stav (poison...)
    popis       TEXT NOT NULL,                                     -- text pro hráče
    cena        INTEGER NOT NULL DEFAULT 0 CHECK (cena >= 0),
    cil         TEXT NOT NULL DEFAULT 'jeden' CHECK (cil IN ('jeden', 'vsichni', 'ja')),
    odstrani_negativni INTEGER NOT NULL DEFAULT 0 CHECK (odstrani_negativni IN (0, 1)),
    obrazek     TEXT,                                              -- soubor ve složce player_cards_p1
    vychozi     INTEGER NOT NULL DEFAULT 0 CHECK (vychozi IN (0, 1)),  -- 1 = karta ve startovním balíčku
    FOREIGN KEY (efekt_id) REFERENCES efekty(id)
);

-- Balíček hráče: které karty a kolik kusů (součet <= max_karet_v_balicku hlídá hra)
CREATE TABLE IF NOT EXISTS hrac_balicek (
    uzivatel_id INTEGER NOT NULL,
    karta_id    INTEGER NOT NULL,
    pocet       INTEGER NOT NULL DEFAULT 1 CHECK (pocet > 0),
    PRIMARY KEY (uzivatel_id, karta_id),
    FOREIGN KEY (uzivatel_id) REFERENCES uzivatele(id) ON DELETE CASCADE,
    FOREIGN KEY (karta_id)    REFERENCES karty(id)
);

-- Sbírka všech vlastněných karet (z ní se skládá balíček)
CREATE TABLE IF NOT EXISTS hrac_sbirka (
    uzivatel_id INTEGER NOT NULL,
    karta_id    INTEGER NOT NULL,
    pocet       INTEGER NOT NULL DEFAULT 1 CHECK (pocet > 0),
    PRIMARY KEY (uzivatel_id, karta_id),
    FOREIGN KEY (uzivatel_id) REFERENCES uzivatele(id) ON DELETE CASCADE,
    FOREIGN KEY (karta_id)    REFERENCES karty(id)
);

-- ============================================================
-- PŘEDMĚTY, INVENTÁŘ, EQUIP
-- ============================================================

CREATE TABLE IF NOT EXISTS predmety (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    nazev          TEXT NOT NULL UNIQUE,
    slot           TEXT CHECK (slot IN ('helma', 'torso', 'rukavice', 'nohavice', 'boty',
                                        'prsten', 'nahrdelnik', 'zbran', 'obourucni_zbran', 'stit')),
                                                                   -- NULL = nenasaditelný (lektvar, materiál)
    bonus_hp       INTEGER NOT NULL DEFAULT 0,
    bonus_mana     INTEGER NOT NULL DEFAULT 0,
    bonus_rychlost INTEGER NOT NULL DEFAULT 0,
    bonus_obrana   INTEGER NOT NULL DEFAULT 0,
    bonus_utok     INTEGER NOT NULL DEFAULT 0,
    popis          TEXT NOT NULL DEFAULT '',
    cena           INTEGER NOT NULL DEFAULT 0 CHECK (cena >= 0)
);

CREATE TABLE IF NOT EXISTS inventar (
    uzivatel_id INTEGER NOT NULL,
    predmet_id  INTEGER NOT NULL,
    pocet       INTEGER NOT NULL DEFAULT 1 CHECK (pocet > 0),
    PRIMARY KEY (uzivatel_id, predmet_id),
    FOREIGN KEY (uzivatel_id) REFERENCES uzivatele(id) ON DELETE CASCADE,
    FOREIGN KEY (predmet_id)  REFERENCES predmety(id)
);

-- Nasazené věci: 1 řádek = 1 obsazený slot
-- (obourucni_zbran vylučuje zbran + stit - hlídá hra)
CREATE TABLE IF NOT EXISTS equip (
    uzivatel_id INTEGER NOT NULL,
    slot        TEXT NOT NULL CHECK (slot IN ('helma', 'torso', 'rukavice', 'nohavice', 'boty',
                                              'prsten_1', 'prsten_2', 'nahrdelnik',
                                              'zbran', 'obourucni_zbran', 'stit')),
    predmet_id  INTEGER NOT NULL,
    PRIMARY KEY (uzivatel_id, slot),
    FOREIGN KEY (uzivatel_id) REFERENCES uzivatele(id) ON DELETE CASCADE,
    FOREIGN KEY (predmet_id)  REFERENCES predmety(id)
);

-- ============================================================
-- NEPŘÁTELÉ
-- ============================================================

CREATE TABLE IF NOT EXISTS nepratele (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    jmeno       TEXT NOT NULL UNIQUE,
    hp          INTEGER NOT NULL CHECK (hp > 0),
    rychlost    INTEGER NOT NULL DEFAULT 1,
    obrana      INTEGER NOT NULL DEFAULT 0,
    utok        INTEGER NOT NULL DEFAULT 1,
    level       INTEGER NOT NULL DEFAULT 1 CHECK (level >= 1),     -- obtížnost
    exp         INTEGER NOT NULL DEFAULT 0,                        -- odměna, např. 200
    mana        INTEGER NOT NULL DEFAULT 3,                        -- mana na tah v souboji
    karet_v_ruce INTEGER NOT NULL DEFAULT 3                        -- velikost ruky v souboji
);

-- Balíček nepřítele (karty, které může hrát)
CREATE TABLE IF NOT EXISTS nepritel_balicek (
    nepritel_id INTEGER NOT NULL,
    karta_id    INTEGER NOT NULL,
    pocet       INTEGER NOT NULL DEFAULT 1 CHECK (pocet > 0),
    PRIMARY KEY (nepritel_id, karta_id),
    FOREIGN KEY (nepritel_id) REFERENCES nepratele(id) ON DELETE CASCADE,
    FOREIGN KEY (karta_id)    REFERENCES karty(id)
);

-- Odměna za porážku: zlato, předmět nebo karta (vždy právě jedno z nich)
CREATE TABLE IF NOT EXISTS nepritel_drop (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    nepritel_id INTEGER NOT NULL,
    typ         TEXT NOT NULL CHECK (typ IN ('zlato', 'predmet', 'karta')),
    mnozstvi    INTEGER NOT NULL DEFAULT 1 CHECK (mnozstvi > 0),   -- u zlata částka
    predmet_id  INTEGER,
    karta_id    INTEGER,
    sance       INTEGER NOT NULL DEFAULT 100 CHECK (sance BETWEEN 1 AND 100),  -- v %
    FOREIGN KEY (nepritel_id) REFERENCES nepratele(id) ON DELETE CASCADE,
    FOREIGN KEY (predmet_id)  REFERENCES predmety(id),
    FOREIGN KEY (karta_id)    REFERENCES karty(id),
    CHECK (
        (typ = 'zlato'   AND predmet_id IS NULL     AND karta_id IS NULL) OR
        (typ = 'predmet' AND predmet_id IS NOT NULL AND karta_id IS NULL) OR
        (typ = 'karta'   AND karta_id   IS NOT NULL AND predmet_id IS NULL)
    )
);

-- ============================================================
-- VZOROVÁ DATA (INSERT OR IGNORE - bezpečné při opakovaném spuštění)
-- ============================================================

INSERT OR IGNORE INTO efekty (nazev, popis, typ, hodnota) VALUES
    ('poison', 'Každé kolo ztratí 2 HP.',   'dot',          2),
    ('slow',   'Rychlost snížena o 1.',     'stat_snizeni', 1),
    ('stun',   'Přeskočí jedno kolo.',      'ovladani',     0);

-- Výchozí balíček (9 karet). sila = cena v mane, cena = cena v obchodě (zlato).
-- Názvy souborů v player_cards_p1 neodpovídají obsahu karet, proto je mapování tady.
INSERT OR IGNORE INTO karty
    (nazev, kategorie, sila, efekt_typ, hodnota, cil, efekt_id, odstrani_negativni, popis, cena, obrazek, vychozi) VALUES
    ('Plamenný výstřel', 'utok',    2, 'damage', 3, 'jeden',   NULL, 0, 'Způsobí 3 poškození vybranému nepříteli.',                     1, 'utok (2).png', 1),
    ('Sekající úder',    'utok',    3, 'damage', 5, 'jeden',   NULL, 0, 'Způsobí 5 poškození vybranému nepříteli.',                     1, 'def (2).png',  1),
    ('Bouře šípů',       'utok',    4, 'damage', 3, 'vsichni', NULL, 0, 'Způsobí 3 poškození všem nepřátelům.',                         2, 'heal (1).png', 1),
    ('Magická bariéra',  'obrana',  1, 'block',  2, 'ja',      NULL, 0, 'Získáš 2 body blokování na tento tah.',                        1, 'utok (3).png', 1),
    ('Pevná zeď',        'obrana',  2, 'block',  4, 'ja',      NULL, 0, 'Získáš 4 body blokování na tento tah.',                        1, 'def (3).png',  1),
    ('Nezlomná vůle',    'obrana',  3, 'block',  6, 'ja',      NULL, 1, 'Získáš 6 bodů blokování a odstraníš 1 negativní efekt.',       2, 'heal (2).png', 1),
    ('Zamrznutí',        'podpora', 1, 'debuff', 1, 'jeden',   (SELECT id FROM efekty WHERE nazev = 'stun'),   0,
        'Vybraný nepřítel vynechá jednu akci v příštím kole.',                                 1, 'utok (1).png', 1),
    ('Jedovatý plyn',    'podpora', 2, 'debuff', 1, 'vsichni', (SELECT id FROM efekty WHERE nazev = 'poison'), 0,
        'Všichni nepřátelé dostanou 1 poškození na začátku svého příštího tahu.',              1, 'def (1).png',  1),
    ('Léčivá esence',    'leceni',  3, 'heal',   6, 'ja',      NULL, 1, 'Obnovíš 6 životů a odstraníš 1 negativní efekt.',              2, 'heal (3).png', 1);

INSERT OR IGNORE INTO predmety (nazev, slot, bonus_utok, bonus_obrana, bonus_rychlost, cena) VALUES
    ('Dřevěný meč',  'zbran', 2, 0, 0, 20),
    ('Kožená helma', 'helma', 0, 1, 0, 15),
    ('Lehké boty',   'boty',  0, 0, 1, 15);

-- Bandita má stejné karty jako hráč, ale míň životů, many a menší ruku
INSERT OR IGNORE INTO nepratele (jmeno, hp, rychlost, obrana, utok, level, exp, mana, karet_v_ruce) VALUES
    ('Bandita', 24, 2, 1, 3, 1, 80, 4, 4),
    ('Slizák',  20, 1, 0, 2, 1, 50, 2, 3),
    ('Goblin',  35, 2, 1, 4, 2, 120, 3, 4);

INSERT OR IGNORE INTO nepritel_balicek (nepritel_id, karta_id, pocet)
    SELECT n.id, k.id, 1 FROM nepratele n, karty k
    WHERE n.jmeno = 'Bandita' AND k.vychozi = 1;

INSERT OR IGNORE INTO nepritel_balicek (nepritel_id, karta_id, pocet)
    SELECT n.id, k.id, 2 FROM nepratele n, karty k
    WHERE n.jmeno = 'Slizák' AND k.nazev IN ('Plamenný výstřel', 'Magická bariéra');

INSERT OR IGNORE INTO nepritel_balicek (nepritel_id, karta_id, pocet)
    SELECT n.id, k.id, 2 FROM nepratele n, karty k
    WHERE n.jmeno = 'Goblin' AND k.kategorie IN ('utok', 'obrana');

-- Drop nemá přirozený unikátní klíč, proto se vkládá jen do prázdné tabulky
INSERT INTO nepritel_drop (nepritel_id, typ, mnozstvi, sance)
    SELECT id, 'zlato', 10, 100 FROM nepratele
    WHERE jmeno = 'Slizák' AND NOT EXISTS (SELECT 1 FROM nepritel_drop);

INSERT INTO nepritel_drop (nepritel_id, typ, mnozstvi, sance)
    SELECT id, 'zlato', 25, 100 FROM nepratele
    WHERE jmeno = 'Goblin' AND NOT EXISTS (SELECT 1 FROM nepritel_drop WHERE nepritel_id = nepratele.id);

INSERT INTO nepritel_drop (nepritel_id, typ, mnozstvi, sance)
    SELECT id, 'zlato', 40, 100 FROM nepratele
    WHERE jmeno = 'Bandita' AND NOT EXISTS (SELECT 1 FROM nepritel_drop WHERE nepritel_id = nepratele.id);

INSERT INTO nepritel_drop (nepritel_id, typ, mnozstvi, predmet_id, sance)
    SELECT n.id, 'predmet', 1, p.id, 30 FROM nepratele n, predmety p
    WHERE n.jmeno = 'Bandita' AND p.nazev = 'Dřevěný meč'
      AND NOT EXISTS (SELECT 1 FROM nepritel_drop d WHERE d.nepritel_id = n.id AND d.typ = 'predmet');
