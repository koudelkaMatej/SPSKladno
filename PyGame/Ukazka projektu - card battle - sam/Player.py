import os
import settings as st
from Card import base_cards
from pathlib import Path
import pygame
import settings as st
class Player(pygame.sprite.Sprite):
    def load_animation_frames(self,base_path=st.PLAYER_IMAGES_PATH, flip=False):
        animation_types = ("attack", "block", "heal", "idle", "death")

        for animation in animation_types:
            path = Path(base_path) / animation

            if not path.is_dir():
                print(f"Warning: Animation path '{path}' not found.")
                self.animations[animation] = []
                continue
            if flip:
                self.animations[animation] = [
                    pygame.transform.flip(
                        pygame.transform.scale_by(
                            pygame.image.load(str(image_path)).convert_alpha(),
                            st.PLAYER_SCALE
                        ),
                        True, False
                    )
                    for image_path in path.glob("*.png")
                ]
            else:
                self.animations[animation] = [
                pygame.transform.scale_by(
                    pygame.image.load(str(image_path)).convert_alpha(),
                    st.PLAYER_SCALE
                )
                for image_path in path.glob("*.png")
            ]

    def __init__(self, name):
        self.animations = {}
        self.load_animation_frames(st.PLAYER_IMAGES_PATH)
        self.current_animation = "idle"
        self.current_frame = 0
        self.image = self.animations[self.current_animation][self.current_frame]
        self.rect = self.image.get_rect(center=(st.PLAYER_BASE_X_POSITION, st.PLAYER_BASE_Y_POSITION))



        self.name = name
        self.health = st.PLAYER_HEALTH
        self.max_health = st.PLAYER_HEALTH
        self.mana = st.PLAYER_MANA
        self.max_mana = st.PLAYER_MANA
        self.mana_regeneration_rate = st.PLAYER_MANA_REGENERATION_RATE  # Mana regenerates by 1 point per turn
        self.speed = st.PLAYER_SPEED
        self.armor = st.PLAYER_BASE_ARMOR  # Armor blocks incoming damage
        self.max_armor = st.PLAYER_BASE_ARMOR_MAX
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

    def update(self):
        self.update_animation_frame()

    def update_animation_frame(self):
        now = pygame.time.get_ticks()
        if not hasattr(self, 'last_update_time'):
            self.last_update_time = now

        if now - self.last_update_time > st.PLAYER_ANIMATION_SPEED:
            self.last_update_time = now
            frames = self.animations[self.current_animation]
            self.current_frame = (self.current_frame + 1) % len(frames)
            self.image = frames[self.current_frame]
            self.rect = self.image.get_rect(center=self.rect.center)


if __name__ == "__main__":
    import main
