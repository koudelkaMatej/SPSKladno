import os
from unittest import case
import settings as st
from Card import base_cards
from pathlib import Path
import pygame
import settings as st
import random as rnd
class Player(pygame.sprite.Sprite):
    def load_animation_frames(self,base_path=st.PLAYER_IMAGES_PATH, flip=False):
        animation_types = ("attack", "block", "heal", "idle", "death", "hurt")
        scale_factor = st.get_player_scale()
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
                            scale_factor
                        ),
                        True, False
                    )
                    for image_path in path.glob("*.png")
                ]
            else:
                self.animations[animation] = [
                pygame.transform.scale_by(
                    pygame.image.load(str(image_path)).convert_alpha(),
                    scale_factor
                )
                for image_path in path.glob("*.png")
            ]

    def add_effect(self, effect):
        """Přidá efekt hráči."""
        if effect.effect_type in [st.EffectType.POISON, st.EffectType.FREEZE, st.EffectType.BURN, st.EffectType.STUN, st.EffectType.SILENCE, st.EffectType.SLOW]:
            self.negative_effects.append(effect)
        elif effect.effect_type in [st.EffectType.HEAL, st.EffectType.DEFENSE, st.EffectType.SUPPORT]:
            self.positive_effects.append(effect)
        else:
            print(f"Effect type {effect.effect_type} not recognized.")
    def take_damage(self, amount):
        """Sníží zdraví hráče o zadanou hodnotu, zohlední brnění."""
        effective_damage = max(0, amount - self.armor)
        self.health -= effective_damage
        self.health = max(0, self.health)  # Zajistí, že zdraví neklesne pod 0

    def add_armor(self, amount):
        """Přidá hráči brnění."""
        self.armor += amount
        self.armor = min(self.armor, self.max_armor)  # Zajistí, že brnění nepřekročí maximum
    def __init__(self, name):
        # Initialize animations and sprite
        self.animations = {}
        self.load_animation_frames(st.PLAYER_IMAGES_PATH)
        self.current_animation = "idle"
        self.current_frame = 0
        self.image = self.animations[self.current_animation][self.current_frame]
        self.rect = self.image.get_rect(midbottom=st.get_scaled_position(st.PLAYER_X_RATIO, st.PLAYER_Y_RATIO))



        # basic stats general
        self.name = name
        self.score = 0
        self.gold = st.PLAYER_STARTING_GOLD  # Starting gold for the player
        self.level = st.PLAYER_LEVEL
        self.experience = st.PLAYER_EXPERIENCE
        self.experience_to_level_up = st.PLAYER_EXPERIENCE_TO_LEVEL_UP
        self.experience_to_level_up_increment = st.PLAYER_EXPERIENCE_TO_LEVEL_UP_INCREMENT



        # basic stats combat
        self.health = st.PLAYER_HEALTH
        self.max_health = st.PLAYER_HEALTH
        self.mana = st.PLAYER_MANA
        self.max_mana = st.PLAYER_MANA
        self.mana_regeneration_rate = st.PLAYER_MANA_REGENERATION_RATE  # Mana regenerates by 1 point per turn
        self.speed = st.PLAYER_SPEED
        self.armor = st.PLAYER_BASE_ARMOR  # Armor blocks incoming damage
        self.max_armor = st.PLAYER_BASE_ARMOR_MAX

        # basic stats inventory

        self.positive_effects = []
        self.negative_effects = []

        self.inventory = []
        self.equipment = {st.ItemCategory.HELMET: None,
                          st.ItemCategory.EARRINGS: None,
                          st.ItemCategory.NECKLACE: None,
                          st.ItemCategory.CLOAK: None,
                          st.ItemCategory.ARMOR: None,
                          st.ItemCategory.LEFT_HAND: None,
                          st.ItemCategory.RIGHT_HAND: None,
                          st.ItemCategory.TWO_HANDED: None,
                          st.ItemCategory.GLOVES: None,
                          st.ItemCategory.PANTS: None,
                          st.ItemCategory.BOOTS: None}

        # deck and hand management
        self.deck = {
            "cards": base_cards.copy(),
            "max_size": st.PLAYER_MAX_DECK_SIZE
        }
        self.hand = []
        self.hand_size = 4  # Počet karet, které hráč drží v ruce
        self.discard_pile = []
        rnd.shuffle(self.deck["cards"])
        self.reset_hand()  # Draw initial hand of cards


    def reset_hand(self):
        """Resetuje ruku hráče na začátku každého kola."""
        self.deck["cards"].extend(self.hand)
        rnd.shuffle(self.deck["cards"])
        self.hand.clear()
        # mozna zatím nechci:    self.discard_pile.clear()
        for i in range(self.hand_size):
            if self.deck["cards"]:
                card = self.deck["cards"].pop()
                self.hand.append(card)
            else:
                print("Deck is empty! Cannot draw more cards.")

    def play_card(self, card,enemies = None):
        """Hráč zahraje kartu, pokud má dostatek many."""
        self.hand.pop(card)
        self.discard_pile.append(card)
        pass


    def remove_negative_effects(self, strength):
        """Odstraní všechny negativní efekty z hráče podle síly."""
        pass

    def apply_effect(self, effects, strength):
        """Aplikuje efekt na hráče."""
        pass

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
            self.rect = self.image.get_rect(midbottom=self.rect.midbottom)


if __name__ == "__main__":
    import main
