"""Práce s databází (SQLite) - registrace, přihlášení, postup a skóre."""
import hashlib
import hmac
import os
import random
import sqlite3
import sys
from contextlib import contextmanager

DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(DIR, "hra.db")
SCHEMA_PATH = os.path.join(DIR, "schema.sql")
VZOROVA_DATA_PATH = os.path.join(DIR, "vzorova_data.sql")


@contextmanager
def pripojit():
    """Spojení s DB: na konci bloku with potvrdí transakci a spojení zavře."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    try:
        with conn:
            yield conn
    finally:
        conn.close()


def inicializovat():
    """Vytvoří tabulky, pokud neexistují."""
    with pripojit() as conn, open(SCHEMA_PATH, encoding="utf-8") as f:
        conn.executescript(f.read())


def nacist_vzorova_data():
    """Vloží vzorové uživatele, skóre atd. (soubor vzorova_data.sql, heslo všech: heslo123)."""
    with pripojit() as conn, open(VZOROVA_DATA_PATH, encoding="utf-8") as f:
        conn.executescript(f.read())


def _hash(heslo, sul):
    return hashlib.pbkdf2_hmac("sha256", heslo.encode(), bytes.fromhex(sul), 100_000).hex()


def registrovat(jmeno, heslo):
    """Vrátí id nového uživatele, nebo None pokud jméno už existuje.

    Novému hráči založí staty (tabulka postup) a výchozí balíček 9 karet.
    """
    sul = os.urandom(16).hex()
    try:
        with pripojit() as conn:
            cur = conn.execute(
                "INSERT INTO uzivatele (jmeno, heslo_hash, sul) VALUES (?, ?, ?)",
                (jmeno, _hash(heslo, sul), sul),
            )
            uid = cur.lastrowid
            conn.execute("INSERT INTO postup (uzivatel_id) VALUES (?)", (uid,))
            for tabulka in ("hrac_sbirka", "hrac_balicek"):
                conn.execute(
                    f"INSERT INTO {tabulka} (uzivatel_id, karta_id) "
                    "SELECT ?, id FROM karty WHERE vychozi = 1",
                    (uid,),
                )
            return uid
    except sqlite3.IntegrityError:
        return None


def prihlasit(jmeno, heslo):
    """Vrátí id uživatele, nebo None při špatných údajích."""
    with pripojit() as conn:
        r = conn.execute(
            "SELECT id, heslo_hash, sul FROM uzivatele WHERE jmeno = ?", (jmeno,)
        ).fetchone()
    if r and hmac.compare_digest(r["heslo_hash"], _hash(heslo, r["sul"])):
        return r["id"]
    return None


STAT_SLOUPCE = {
    "skore", "hp", "max_hp", "mana", "rychlost", "obrana", "utok", "level", "exp",
    "zlato", "max_karet_v_balicku", "max_karet_v_ruce", "odpocinek",
}


def nacist_postup(uzivatel_id):
    """Vrátí řádek se staty hráče (sqlite3.Row), nebo None."""
    with pripojit() as conn:
        return conn.execute(
            "SELECT * FROM postup WHERE uzivatel_id = ?", (uzivatel_id,)
        ).fetchone()


def ulozit_postup(uzivatel_id, **staty):
    """Např. ulozit_postup(1, level=2, exp=30, zlato=100)."""
    neplatne = set(staty) - STAT_SLOUPCE
    if neplatne or not staty:
        raise ValueError(f"Neplatné staty: {neplatne or 'žádné'}")
    sloupce = ", ".join(f"{k} = ?" for k in staty)
    with pripojit() as conn:
        conn.execute(
            f"UPDATE postup SET {sloupce}, aktualizovano = datetime('now') WHERE uzivatel_id = ?",
            (*staty.values(), uzivatel_id),
        )


def pridat_skore(uzivatel_id, body, uroven=1):
    with pripojit() as conn:
        conn.execute(
            "INSERT INTO skore (uzivatel_id, body, uroven) VALUES (?, ?, ?)",
            (uzivatel_id, body, uroven),
        )


def zebricek(limit=10):
    with pripojit() as conn:
        return conn.execute(
            "SELECT u.jmeno, MAX(s.body) AS body, MAX(s.uroven) AS uroven "
            "FROM skore s JOIN uzivatele u ON u.id = s.uzivatel_id "
            "GROUP BY u.id ORDER BY body DESC LIMIT ?",
            (limit,),
        ).fetchall()


_KARTY_SQL = (
    "SELECT k.id, k.nazev, k.kategorie, k.sila AS mana, k.efekt_typ, k.hodnota, k.cil, "
    "k.odstrani_negativni, k.popis, k.cena, k.obrazek, e.nazev AS efekt, {pocet} AS pocet "
    "FROM {tabulka} b JOIN karty k ON k.id = b.karta_id "
    "LEFT JOIN efekty e ON e.id = k.efekt_id WHERE b.{klic} = ? ORDER BY k.id"
)


def nacist_balicek_hrace(uzivatel_id):
    """Karty z balíčku hráče (JOIN karty + efekty), sloupec pocet = kolik kusů."""
    sql = _KARTY_SQL.format(pocet="b.pocet", tabulka="hrac_balicek", klic="uzivatel_id")
    with pripojit() as conn:
        return conn.execute(sql, (uzivatel_id,)).fetchall()


def nacist_nepritele(jmeno):
    """Vrátí (řádek nepřítele, jeho karty), nebo (None, [])."""
    with pripojit() as conn:
        nepritel = conn.execute("SELECT * FROM nepratele WHERE jmeno = ?", (jmeno,)).fetchone()
        if nepritel is None:
            return None, []
        sql = _KARTY_SQL.format(pocet="b.pocet", tabulka="nepritel_balicek", klic="nepritel_id")
        return nepritel, conn.execute(sql, (nepritel["id"],)).fetchall()


def vylosovat_zlato(nepritel_id):
    """Zlato z dropu nepřítele (každý drop padne s pravděpodobností sance %)."""
    with pripojit() as conn:
        dropy = conn.execute(
            "SELECT mnozstvi, sance FROM nepritel_drop WHERE nepritel_id = ? AND typ = 'zlato'",
            (nepritel_id,),
        ).fetchall()
    return sum(d["mnozstvi"] for d in dropy if random.randint(1, 100) <= d["sance"])


def ulozit_vyhru(uzivatel_id, body, exp, zlato):
    """Po vítězství: zapíše skóre do historie a přičte exp, zlato a nejlepší skóre do postupu."""
    postup = nacist_postup(uzivatel_id)
    pridat_skore(uzivatel_id, body, postup["level"])
    ulozit_postup(
        uzivatel_id,
        exp=postup["exp"] + exp,
        zlato=postup["zlato"] + zlato,
        skore=max(postup["skore"], body),
    )


if __name__ == "__main__":
    inicializovat()
    print("Databáze vytvořena:", DB_PATH)
    if "vzorova" in sys.argv[1:]:
        nacist_vzorova_data()
        print("Vzorová data načtena.")
