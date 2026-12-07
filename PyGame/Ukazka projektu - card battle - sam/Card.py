import pygame
import settings as st

def Card(image_path, nazev, kategorie, mana_cost, sila, cena, efekt = None, sila_efekt = None):
    """Vytvoří kartu s danými parametry."""
    return {
        "nazev": nazev,
        "kategorie": kategorie,
        "mana_cost": mana_cost,  # Mana cost of the card
        "cena": cena,
        "efekt" : efekt,
        "sila_efektu": sila_efekt,  # Strength of the effect (for support cards)
        "sila": sila,  # Strength of the card (for attack cards)
        "image_path": image_path
    }



c1 = Card(st.PLAYER_BASE_CARD_PATH + "Bouře šípů.png", "Bouře šípů", st.CattegoryType.ATTACK, 4, 3, 2)
c2 = Card(st.PLAYER_BASE_CARD_PATH + "Jedovatý plyn.png", "Jedovatý plyn", st.CattegoryType.SUPPORT, 2, 1, 1)
c3 = Card(st.PLAYER_BASE_CARD_PATH + "Léčivá esence.png", "Léčivá esence", st.CattegoryType.SUPPORT, 3, 6, 2, st.EffectType.NEGATE_DEBUFF, 1)
c4 = Card(st.PLAYER_BASE_CARD_PATH + "Magická bariéra.png", "Magická bariéra", st.CattegoryType.DEFENSE, 1, 2, 1)
c5 = Card(st.PLAYER_BASE_CARD_PATH + "Nezlomná vůle.png", "Nezlomná vůle", st.CattegoryType.DEFENSE, 3, 6, 2, st.EffectType.NEGATE_DEBUFF, 1)
c6 = Card(st.PLAYER_BASE_CARD_PATH + "Pevná zeď.png", "Pevná zeď", st.CattegoryType.DEFENSE, 2, 4, 1)
c7 = Card(st.PLAYER_BASE_CARD_PATH + "Plamenný výstřel.png", "Plamenný výstřel", st.CattegoryType.ATTACK, 2, 3, 1)
c8 = Card(st.PLAYER_BASE_CARD_PATH + "Sekající úder.png", "Sekající úder", st.CattegoryType.ATTACK, 3, 5, 1)
c9 = Card(st.PLAYER_BASE_CARD_PATH + "Zamrznutí.png", "Zamrznutí", st.CattegoryType.SUPPORT, 1, 0, 1, st.EffectType.STUN, 1)
base_cards = [c1, c2, c3, c4, c5, c6, c7, c8, c9]
