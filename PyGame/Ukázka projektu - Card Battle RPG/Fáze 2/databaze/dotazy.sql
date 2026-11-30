-- Ukázkové SELECT dotazy (JOIN, WHERE, ORDER BY, GROUP BY, LIKE).
-- Spuštění např.: sqlite3 hra.db < dotazy.sql

-- 1) Žebříček: nejlepší skóre každého hráče (JOIN + GROUP BY + ORDER BY)
SELECT u.jmeno, MAX(s.body) AS nejlepsi_skore, COUNT(*) AS pocet_her
FROM skore s
JOIN uzivatele u ON u.id = s.uzivatel_id
GROUP BY u.id
ORDER BY nejlepsi_skore DESC;

-- 2) Balíček hráče s popisem karet (JOIN přes M:N tabulku)
SELECT k.nazev, k.kategorie, k.sila AS mana, k.popis
FROM hrac_balicek b
JOIN uzivatele u ON u.id = b.uzivatel_id
JOIN karty k ON k.id = b.karta_id
WHERE u.jmeno = 'Aragorn'
ORDER BY k.sila, k.nazev;

-- 3) Vyhledávání hráčů podle části jména (LIKE)
SELECT id, jmeno, vytvoren FROM uzivatele WHERE jmeno LIKE '%a%' ORDER BY jmeno;

-- 4) Karty, které stojí alespoň 3 many a mají negativní efekt (WHERE + LEFT JOIN)
SELECT k.nazev, k.sila, e.nazev AS efekt
FROM karty k
LEFT JOIN efekty e ON e.id = k.efekt_id
WHERE k.sila >= 3
ORDER BY k.sila DESC;

-- 5) Počet karet podle kategorie (GROUP BY)
SELECT kategorie, COUNT(*) AS pocet, SUM(sila) AS soucet_many
FROM karty
GROUP BY kategorie
ORDER BY pocet DESC;

-- 6) Nepřátelé a jejich balíčky (JOIN + GROUP BY)
SELECT n.jmeno, n.hp, n.mana, SUM(b.pocet) AS karet_v_balicku
FROM nepratele n
JOIN nepritel_balicek b ON b.nepritel_id = n.id
GROUP BY n.id
ORDER BY n.level, n.hp;

-- 7) Nasazená výbava hráčů (JOIN přes tři tabulky)
SELECT u.jmeno, e.slot, p.nazev, p.bonus_utok, p.bonus_obrana
FROM equip e
JOIN uzivatele u ON u.id = e.uzivatel_id
JOIN predmety p ON p.id = e.predmet_id
ORDER BY u.jmeno, e.slot;
