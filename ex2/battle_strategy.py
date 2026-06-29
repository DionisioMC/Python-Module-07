from abc import ABC, abstractmethod
from ex0.creature import Creature


class BattleStrategy(ABC):
    @abstractmethod
    def act(self, creature: Creature):
        pass

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        pass


class NormalStrategy(BattleStrategy):
    def act(self, creature: Creature):
        print(creature.attack())

    def is_valid(self, creature: Creature) -> bool:
        if isinstance(creature, Creature):
            return True
        else:
            return False
