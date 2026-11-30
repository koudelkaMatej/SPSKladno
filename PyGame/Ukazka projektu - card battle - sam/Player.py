import settings as st

class Player:
    def __init__(self, name):
        self.name = name
        self.health = st.PLAYER_HEALTH
        self.mana = st.PLAYER_MANA
        self.mana_regeneration_rate = 1  # Mana regenerates by 1 point per turn
        self.speed = st.PLAYER_SPEED
        self.armor = 0  # Armor blocks incoming damage
        self.level = st.PLAYER_LEVEL
        self.experience = st.PLAYER_EXPERIENCE
        self.experience_to_level_up = st.PLAYER_EXPERIENCE_TO_LEVEL_UP
        self.experience_to_level_up_increment = st.PLAYER_EXPERIENCE_TO_LEVEL_UP_INCREMENT
        self.effects = []
        self.score = 0
        self.gold = 10
        self.inventory = []
        self.equipment = {"Prilba": None, 
                          "Naušnice": None,
                          "Náhrdelník": None,
                          "Zbroj": None, 
                          "Levá ruka": None,
                          "Pravá ruka": None,
                          "Obouruka": None,
                          "Rukavice": None,
                          "Kalhoty": None,
                          "Boty": None}
        self.deck = {
            "cards": [],
            "max_size": st.PLAYER_MAX_DECK_SIZE
        }
        self.hand = []
        self.discard_pile = []