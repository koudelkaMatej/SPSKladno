import settings as st
from Player import Player
from Card import base_cards
class Enemy(Player):
    def __init__(self, name, health, mana, speed, level, experience, item_to_drop=None, card_to_drop=None, item_drop_rate=0.2, card_drop_rate=0.05):
        super().__init__(name)

        self.health = health
        self.mana = mana
        self.speed = speed
        self.level = level
        self.experience = experience

        self.deck = base_cards.copy()
        self.discard_pile = []

        self.item_drop_rate = item_drop_rate
        self.card_drop_rate = card_drop_rate

        self.item_to_drop = item_to_drop
        self.card_to_drop = card_to_drop