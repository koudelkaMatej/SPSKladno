import settings as st
from Card import base_cards
class Player:
    def __init__(self, name):
        self.name = name
        self.health = st.PLAYER_HEALTH
        self.max_health = st.PLAYER_HEALTH
        self.mana = st.PLAYER_MANA
        self.max_mana = st.PLAYER_MANA
        self.mana_regeneration_rate = st.PLAYER_MANA_REGENERATION_RATE  # Mana regenerates by 1 point per turn
        self.speed = st.PLAYER_SPEED
        self.armor = st.PLAYER_BASE_ARMOR  # Armor blocks incoming damage
        self.level = st.PLAYER_LEVEL
        self.experience = st.PLAYER_EXPERIENCE
        self.experience_to_level_up = st.PLAYER_EXPERIENCE_TO_LEVEL_UP
        self.experience_to_level_up_increment = st.PLAYER_EXPERIENCE_TO_LEVEL_UP_INCREMENT
        self.effects = []
        self.score = 0
        self.gold = st.PLAYER_STARTING_GOLD  # Starting gold for the player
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
            "cards": base_cards.copy(),
            "max_size": st.PLAYER_MAX_DECK_SIZE
        }
        self.hand = []
        self.discard_pile = []
