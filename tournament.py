from ex0.creature import Creature
from ex0 import AquaFactory, FlameFactory
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex2 import BattleStrategy, NormalStrategy, DefensiveStrategy
from ex2 import AgressiveStrategy, BattleException


def battle(creatures: list[tuple[Creature, BattleStrategy]]):
    print("*** Tournament ***")
    print(f"{len(creatures)} opponents involved\n")
    try:
        for i in range(len(creatures)):
            for j in range(i + 1, len(creatures)):
                creature = creatures[i]
                opponent = creatures[j]
                print("* Battle *")
                print(creature[0].describe())
                print("vs.")
                print(opponent[0].describe())
                print("now fight!")
                creature[1].act(creature[0])
                opponent[1].act(opponent[0])
                print()
    except BattleException as e:
        print(e)
        print()


if __name__ == "__main__":
    flame = FlameFactory()
    aqua = AquaFactory()
    healing = HealingCreatureFactory()
    transform = TransformCreatureFactory()
    normal = NormalStrategy()
    defensive = DefensiveStrategy()
    aggresive = AgressiveStrategy()
    battles: list[list[tuple[Creature, BattleStrategy]]] = [
        [(flame.create_base(), normal), (healing.create_base(), defensive)],
        [(flame.create_base(), aggresive), (healing.create_base(), defensive)],
        [(aqua.create_base(), normal), (healing.create_base(), defensive),
         (transform.create_base(), aggresive)]]
    for i in range(len(battles)):
        round: list[tuple[Creature, BattleStrategy]] = battles[i]
        if not all([creature[1].is_valid(creature[0]) for creature in round]):
            print(f"Tournament {i} (error)")
            battle(round)
        elif len(round) == 2:
            print(f"Tournament {i} (basic)")
            battle(round)
        elif len(round) > 2:
            print(f"Tournament {i} (multiple)")
            battle(round)
        else:
            print("Cannot do tournament with no contestants or just one")
