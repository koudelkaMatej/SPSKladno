-- Vzorová data (DML - INSERT). Načtení: python database.py vzorova
-- Heslo všech vzorových uživatelů: heslo123
-- Skript je bezpečné spustit opakovaně (INSERT OR IGNORE / NOT EXISTS).

INSERT OR IGNORE INTO uzivatele (jmeno, heslo_hash, sul) VALUES
    ('Aragorn', '116456c0443812ab9ff6ff722125f2c649a184160f5e6798936fae0452743a93', 'a1a1a1a1a1a1a1a1a1a1a1a1a1a1a1a1'),
    ('Eowyn',   '10eb6914425c05e88d46f144842606c71bdf3baf8099d1f77315be42eec59225', 'b2b2b2b2b2b2b2b2b2b2b2b2b2b2b2b2'),
    ('Gimli',   '069e80f8f8ba3e622bf27f9b7788f7d3e6c333a07c552cf77a7f1c24b070c37d', 'c3c3c3c3c3c3c3c3c3c3c3c3c3c3c3c3');

INSERT OR IGNORE INTO postup (uzivatel_id, skore, level, exp, zlato)
    SELECT id, 310, 3, 400, 120 FROM uzivatele WHERE jmeno = 'Aragorn'
    UNION ALL SELECT id, 205, 2, 180, 60 FROM uzivatele WHERE jmeno = 'Eowyn'
    UNION ALL SELECT id, 120, 1, 80, 40 FROM uzivatele WHERE jmeno = 'Gimli';

INSERT OR IGNORE INTO hrac_sbirka (uzivatel_id, karta_id, pocet)
    SELECT u.id, k.id, 1 FROM uzivatele u, karty k
    WHERE u.jmeno IN ('Aragorn', 'Eowyn', 'Gimli') AND k.vychozi = 1;

INSERT OR IGNORE INTO hrac_balicek (uzivatel_id, karta_id, pocet)
    SELECT u.id, k.id, 1 FROM uzivatele u, karty k
    WHERE u.jmeno IN ('Aragorn', 'Eowyn', 'Gimli') AND k.vychozi = 1;

INSERT INTO skore (uzivatel_id, body, uroven)
    SELECT u.id, v.body, v.uroven
    FROM (SELECT 'Aragorn' AS jmeno, 310 AS body, 3 AS uroven
          UNION ALL SELECT 'Aragorn', 250, 2
          UNION ALL SELECT 'Eowyn', 205, 2
          UNION ALL SELECT 'Eowyn', 150, 1
          UNION ALL SELECT 'Gimli', 120, 1) v
    JOIN uzivatele u ON u.jmeno = v.jmeno
    WHERE NOT EXISTS (SELECT 1 FROM skore s WHERE s.uzivatel_id = u.id AND s.body = v.body);

INSERT OR IGNORE INTO inventar (uzivatel_id, predmet_id, pocet)
    SELECT u.id, p.id, 1 FROM uzivatele u, predmety p
    WHERE (u.jmeno = 'Aragorn' AND p.nazev = 'Dřevěný meč')
       OR (u.jmeno = 'Eowyn'   AND p.nazev = 'Kožená helma')
       OR (u.jmeno = 'Gimli'   AND p.nazev = 'Lehké boty');

INSERT OR IGNORE INTO equip (uzivatel_id, slot, predmet_id)
    SELECT u.id, p.slot, p.id FROM uzivatele u, predmety p
    WHERE (u.jmeno = 'Aragorn' AND p.nazev = 'Dřevěný meč')
       OR (u.jmeno = 'Eowyn'   AND p.nazev = 'Kožená helma')
       OR (u.jmeno = 'Gimli'   AND p.nazev = 'Lehké boty');

INSERT OR IGNORE INTO hrac_efekty (uzivatel_id, efekt_id, zbyva_kol)
    SELECT u.id, e.id, 2 FROM uzivatele u, efekty e
    WHERE (u.jmeno = 'Aragorn' AND e.nazev = 'poison')
       OR (u.jmeno = 'Eowyn'   AND e.nazev = 'slow')
       OR (u.jmeno = 'Gimli'   AND e.nazev = 'stun');
