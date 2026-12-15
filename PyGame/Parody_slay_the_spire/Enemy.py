import settings as st
from Player import Player
from Card import base_cards
import pygame
class Enemy(Player):

    def __init__(self, name, health, mana, speed, level, experience, items = None,  cards=None):
        super().__init__(name)
        self.animations = {}
        self.load_animation_frames(st.BANDIT_IMAGES_PATH, flip=True)  # Load enemy animations and flip them horizontally
        self.current_animation = "idle"
        self.current_frame = 0
        self.image = self.animations[self.current_animation][self.current_frame]
        self.rect = self.image.get_rect(midbottom=st.get_scaled_position(st.BANDIT_X_RATIO, st.BANDIT_Y_RATIO))  # Umístění nepřítele na pravou stranu obrazovky
        self.health = health
        self.mana = mana
        self.speed = speed
        self.level = level
        self.experience = experience

        self.deck = base_cards.copy()
        self.discard_pile = []

        self.items = items # priklad
        self.cards = cards if cards is not None else self.deck.copy()  # Pokud nejsou karty předány, použijeme výchozí balíček
