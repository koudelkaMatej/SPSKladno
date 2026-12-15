from numpy import append

from Enemy import Enemy
class EnemyBuilder:

    def __init__(self, name):
        self.name = name
        self.health = 100
        self.mana = 50
        self.speed = 10
        self.level = 1
        self.experience = 10
        self.items = []
        self.cards = {}

    def set_health(self, health):
        self.health = health
        return self

    def set_mana(self, mana):
        self.mana = mana
        return self

    def set_speed(self, speed):
        self.speed = speed
        return self

    def set_level(self, level):
        self.level = level
        return self

    def set_experience(self, experience):
        self.experience = experience
        return self

    def add_item_to_drop(self, item):
        self.items.append(item)
        return self

    def add_card_to_drop(self, card, drop_rate=0.05):
        self.cards[card] = drop_rate
        return self

    def build(self):
        return Enemy(
            name=self.name,
            health=self.health,
            mana=self.mana,
            speed=self.speed,
            level=self.level,
            experience=self.experience,
            items=self.items,
            cards=self.cards
        )
