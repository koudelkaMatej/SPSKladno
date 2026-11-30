import settings as st
from Player import Player

class Enemy(Player):
    def __init__(self, name, health, mana, speed, level, experience, item_to_drop=None, card_to_drop=None):
        super().__init__(name)
        self.health = health
        self.mana = mana
        self.speed = speed
        self.level = level
        self.experience = experience
        self.deck = []
        self.discard_pile = []
        self.item_drop_rate = 0.2  # Default drop rate for items
        self.card_drop_rate = 0.05  # Default drop rate for cards
        self.item_to_drop = item_to_drop
        self.card_to_drop = card_to_drop


