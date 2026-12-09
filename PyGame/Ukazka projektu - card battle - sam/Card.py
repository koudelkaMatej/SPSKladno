import pygame
import settings as st

class Card:
    """Vytvoří kartu s danými parametry."""
    def __init__(self, image_path, nazev, kategorie, mana_cost, cena, sila=0, efekt=None, sila_efektu=0):
        self.image = pygame.image.load(image_path)
        self.image = pygame.transform.scale(self.image, (st.CARD_SCALE_X * self.image.get_width(), st.CARD_SCALE_Y * self.image.get_height()))
        self.rect = self.image.get_rect()
        self.nazev = nazev
        self.kategorie = kategorie
        self.mana_cost = mana_cost  # Mana cost of the card
        self.cena = cena
        self.efekt = efekt
        self.sila_efektu = sila_efektu  # Strength of the effect (for support cards)
        self.sila = sila  # Strength of the card (for attack cards)



c1 = Card(st.PLAYER_BASE_CARD_PATH + "Bouře šípů.png", "Bouře šípů", st.CattegoryType.ATTACK, 4, 2, 3)
c2 = Card(st.PLAYER_BASE_CARD_PATH + "Jedovatý plyn.png", "Jedovatý plyn", st.CattegoryType.SUPPORT, 2, 1,st.EffectType.POISON, 1)
c3 = Card(st.PLAYER_BASE_CARD_PATH + "Léčivá esence.png", "Léčivá esence", st.CattegoryType.SUPPORT, 3, 2, 6, st.EffectType.NEGATE_DEBUFF, 1) # vyresit heal a debuff
c4 = Card(st.PLAYER_BASE_CARD_PATH + "Magická bariéra.png", "Magická bariéra", st.CattegoryType.DEFENSE, 1, 2, 1)
c5 = Card(st.PLAYER_BASE_CARD_PATH + "Nezlomná vůle.png", "Nezlomná vůle", st.CattegoryType.DEFENSE, 3, 6, 2, st.EffectType.NEGATE_DEBUFF, 1)
c6 = Card(st.PLAYER_BASE_CARD_PATH + "Pevná zeď.png", "Pevná zeď", st.CattegoryType.DEFENSE, 2, 1, 4)
c7 = Card(st.PLAYER_BASE_CARD_PATH + "Plamenný výstřel.png", "Plamenný výstřel", st.CattegoryType.ATTACK, 2, 3, 1)
c8 = Card(st.PLAYER_BASE_CARD_PATH + "Sekající úder.png", "Sekající úder", st.CattegoryType.ATTACK, 3, 5, 1)
c9 = Card(st.PLAYER_BASE_CARD_PATH + "Zamrznutí.png", "Zamrznutí", st.CattegoryType.SUPPORT, 1, 0, 1, st.EffectType.FREEZE, 1)
base_cards = [c1, c2, c3, c4, c5, c6, c7, c8, c9]
