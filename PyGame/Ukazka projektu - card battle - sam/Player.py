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
                            st.get_player_scale()
                        ),
                        True, False
                    )
                    for image_path in path.glob("*.png")
                ]
            else:
                self.animations[animation] = [
                pygame.transform.scale_by(
                    pygame.image.load(str(image_path)).convert_alpha(),
                    st.get_player_scale()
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
        self.positive_effects = []
        self.negative_effects = []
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

    def play_card(self, card,enemy = None):
        """Hráč zahraje kartu, pokud má dostatek many."""
        self.hand.pop(card)
        self.discard_pile.append(card)
        match card.effects:
            case {st.EffectType.ATTACK: effect}:
                if effect["targets"] == "all":
                    for target in list(enemy):
                        target.take_damage(effect["amount"])
                else:
                    enemy.take_damage(effect["amount"])
            case {st.EffectType.DEFENSE: effect}:
                self.armor += effect["amount"]
                if self.armor > self.max_armor:
                    self.armor = self.max_armor
            case {st.EffectType.HEAL: effect}:
                self.health += effect["amount"]
                if self.health > self.max_health:
                    self.health = self.max_health
            case {st.EffectType.NEGATE_DEBUFF: effect}:
                self.remove_negative_effects(effect["amount"])  
            case {st.EffectType.POISON: effect}:
                enemy.negative_effects.append({"type": st.EffectType.POISON, "strength": effect["amount"], "duration": effect["duration"]})
            case _:
                print("Unknown card effect!")
       


    def remove_negative_effects(self, strength):
        """Odstraní všechny negativní efekty z hráče podle síly."""
        for i in range(strength):
            if self.negative_effects:
                self.negative_effects.pop(rnd.randint(0, len(self.negative_effects) - 1))

    def apply_effect(self, effects, strength):
        """Aplikuje efekt na hráče."""
        if effect_type == st.EffectType.POISON:
            self.negative_effects.append({"type": st.EffectType.POISON, "strength": strength})
        elif effect_type == st.EffectType.FREEZE:
            self.negative_effects.append({"type": st.EffectType.FREEZE, "strength": strength})
        elif effect_type == st.EffectType.STUN:
            self.negative_effects.append({"type": st.EffectType.STUN, "strength": strength})
        enemy.negative_effects.append({"type": st.EffectType.POISON, "strength": effect["amount"], "duration": effect["duration"]})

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
