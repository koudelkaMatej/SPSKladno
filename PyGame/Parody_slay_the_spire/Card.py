import pygame
import settings as st

class Effect:
    def __init__(self, effect_type, amount, duration=0, targets=1):
        self.effect_type = effect_type
        self.amount = amount
        self.duration = duration
        self.targets = targets

    def increase_amount(self, additional_amount):
        """Zvýší množství efektu."""
        self.amount += additional_amount
    def prolonge_duration(self, additional_duration):
        """Prodlouží dobu trvání efektu."""
        self.duration += additional_duration

    def decrease_duration(self):
        """Sníží dobu trvání efektu o 1 a vrátí True, pokud efekt vypršel."""
        self.duration -= 1
        if self.duration <= 0:
            self.delete_effect()  # Odstraní efekt, pokud vypršel

    def delete_effect(self):
        """Odstraní efekt."""
        del self

    def apply(self, target):
        """Aplikuje efekt na cíl."""
        target.add_effect(self)  # Předpokládá, že cíl má metodu add_effect
        # Přidejte další efekty podle potřeby

class Card:
    """Vytvoří kartu s danými parametry."""
    def __init__(self, image_path, nazev, mana_cost, cena, efects:dict):
        # image and
        self.image_path = image_path
        self.original_image = pygame.image.load(image_path)  # Uložíme originální obrázek
        self.image = self.original_image.copy()
        self.rescale_image()  # Prvotní škálování
        self.rect = self.image.get_rect()


        self.nazev = nazev
        self.mana_cost = mana_cost  # Mana cost of the card
        self.cena = cena
        self.effects = efects  # Dictionary of effects, e.g., {"poison": 2, "heal": 3}

    def rescale_image(self):
        """Přescaluje obrázek karty podle aktuálního rozlišení."""
        scaled_width = st.CARD_SCALE_X * self.original_image.get_width() * st.get_scale_factor()
        scaled_height = st.CARD_SCALE_Y * self.original_image.get_height() * st.get_scale_factor()
        self.image = pygame.transform.scale(self.original_image, (int(scaled_width), int(scaled_height)))
        self.rect = self.image.get_rect()  # Aktualizuj rect po přescalování







c1 = Card(st.PLAYER_BASE_CARD_PATH + "Bouře šípů.png", "Bouře šípů", 4, 2, [Effect(st.EffectType.ATTACK, 3, 0, 100)])
c2 = Card(st.PLAYER_BASE_CARD_PATH + "Jedovatý plyn.png", "Jedovatý plyn", 2, 1, [Effect(st.EffectType.POISON, 1, 1, 100)])
c3 = Card(st.PLAYER_BASE_CARD_PATH + "Léčivá esence.png", "Léčivá esence", 3, 2, [Effect(st.EffectType.HEAL, 6, 0, 1), Effect(st.EffectType.NEGATE_DEBUFF, 1, 0, 1)])
c4 = Card(st.PLAYER_BASE_CARD_PATH + "Magická bariéra.png", "Magická bariéra", 1, 2, [Effect(st.EffectType.DEFENSE, 2, 1, 0)])
c5 = Card(st.PLAYER_BASE_CARD_PATH + "Nezlomná vůle.png", "Nezlomná vůle", 3, 6, [Effect(st.EffectType.DEFENSE, 2, 1, 1)])
c6 = Card(st.PLAYER_BASE_CARD_PATH + "Pevná zeď.png", "Pevná zeď", 2, 1, [Effect(st.EffectType.DEFENSE, 4, 1, 1)])
c7 = Card(st.PLAYER_BASE_CARD_PATH + "Plamenný výstřel.png", "Plamenný výstřel", 2, 1, [Effect(st.EffectType.ATTACK, 3, 0, 1)])
c8 = Card(st.PLAYER_BASE_CARD_PATH + "Sekající úder.png", "Sekající úder", 3, 1, [Effect(st.EffectType.ATTACK, 5, 0, 1)])
c9 = Card(st.PLAYER_BASE_CARD_PATH + "Zamrznutí.png", "Zamrznutí", 1, 1, [Effect(st.EffectType.FREEZE, 1, 1, 1)])
base_cards = [c1, c2, c3, c4, c5, c6, c7, c8, c9]
