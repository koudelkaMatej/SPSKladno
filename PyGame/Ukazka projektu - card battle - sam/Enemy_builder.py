from Enemy import Enemy 
class EnemyBuilder:

    def __init__(self, name):
        self.name = name
        self.health = 100
        self.mana = 50
        self.speed = 10
        self.level = 1
        self.experience = 10

        self.item_to_drop = None
        self.card_to_drop = None

        self.item_drop_rate = 0.2
        self.card_drop_rate = 0.05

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

    def set_item_drop(self, item, drop_rate=0.2):
        self.item_to_drop = item
        self.item_drop_rate = drop_rate
        return self

    def set_card_drop(self, card, drop_rate=0.05):
        self.card_to_drop = card
        self.card_drop_rate = drop_rate
        return self

    def build(self):
        return Enemy(
            name=self.name,
            health=self.health,
            mana=self.mana,
            speed=self.speed,
            level=self.level,
            experience=self.experience,
            item_to_drop=self.item_to_drop,
            card_to_drop=self.card_to_drop,
            item_drop_rate=self.item_drop_rate,
            card_drop_rate=self.card_drop_rate
        )