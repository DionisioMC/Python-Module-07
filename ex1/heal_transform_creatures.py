from ex0.creature import Creature
from .capabilities import HealCapability, TransformCapability


class Sproutling(Creature, HealCapability):
    def __init__(self) -> None:
        super().__init__("Sproutling", "Grass")

    def attack(self) -> str:
        return (f"{self._name} uses Vine Whip!")

    def heal(self) -> str:
        return (f"{self._name} heals itself for a small amount")


class Bloomelle(Creature, HealCapability):
    def __init__(self) -> None:
        super().__init__("Bloomelle", "Grass/Fairy")

    def attack(self) -> str:
        return (f"{self._name} uses Petal Dance!")

    def heal(self) -> str:
        return (f"{self._name} heals itself and others for a large amount")


class Shiftling(Creature, TransformCapability):
    def __init__(self) -> None:
        super().__init__("Shiftling", "Normal")
        self._is_transformed = False

    def attack(self) -> str:
        string = ""
        if self._is_transformed:
            string = (f"{self._name} performs a boosted strike!")
        else:
            string = (f"{self._name} attacks normally.")
        return string

    def transform(self) -> str:
        string = ""
        if not self._is_transformed:
            self._is_transformed = True
            string = (f"{self._name} shifts into a sharper form!")
        else:
            string = (f"{self._name} is already transformed!")
        return string

    def revert(self) -> str:
        string = ""
        if self._is_transformed:
            self._is_transformed = False
            string = (f"{self._name} returns to normal.")
        else:
            string = (f"{self._name} is not transformed.")
        return string


class Morphagon(Creature, TransformCapability):
    def __init__(self) -> None:
        super().__init__("Morphagon", "Normal/Dragon")
        self._is_transformed = False

    def attack(self) -> str:
        string = ""
        if self._is_transformed:
            string = (f"{self._name} unleashes a devastating morph strike!")
        else:
            string = (f"{self._name} attacks normally.")
        return string

    def transform(self) -> str:
        string = ""
        if not self._is_transformed:
            self._is_transformed = True
            string = (f"{self._name} morphs into a dragonic battle form!")
        else:
            string = (f"{self._name} is already transformed!")
        return string

    def revert(self) -> str:
        string = ""
        if self._is_transformed:
            self._is_transformed = False
            string = (f"{self._name} stabilizes its form.")
        else:
            string = (f"{self._name} is not transformed.")
        return string
