import settings as st
class Effect:
    def __init__(self, effect_type, amount, duration=0, targets=1):
        self.effect_type = effect_type
        self.icon = st.EFFECT_ICONS.get(effect_type, "?")  # Default to "?" if not found
        self.amount = amount
        self.duration = duration
        self.target = targets # player, enemy, all_enemies
        if effect_type in [st.EffectType.POISON, st.EffectType.FREEZE, st.EffectType.BURN, st.EffectType.STUN, st.EffectType.SILENCE, st.EffectType.SLOW]:
            self.is_positive = False
        elif effect_type in [st.EffectType.HEAL, st.EffectType.DEFENSE, st.EffectType.NEGATE_DEBUFF]:
            self.is_positive = True
        else:
            self.is_positive = None  # Unknown effect type

    def increase_amount(self, additional_amount):
        """Zvýší množství efektu."""
        self.amount += additional_amount
    def prolonge_duration(self, additional_duration):
        """Prodlouží dobu trvání efektu."""
        self.duration += additional_duration

    def decrease_duration(self):
        """Sníží dobu trvání efektu o 1 a vrátí True, pokud efekt vypršel."""
        self.duration -= 1
        if self.duration <= 0:
            self.delete_effect()  # Odstraní efekt, pokud vypršel

    def delete_effect(self):
        """Odstraní efekt."""
        del self

    def apply(self, target):
        """Aplikuje efekt na cíl."""
        target.add_effect(self)  # Předpokládá, že cíl má metodu add_effect
        # Přidejte další efekty podle potřeby
