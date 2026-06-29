from ex0 import CreatureFactory, FlameFactory, AquaFactory


def test_factory(factory: CreatureFactory):
    print("Testing factory")
    base = factory.create_base()
    print(base.describe())
    print(base.attack())
    evo = factory.create_evolved()
    print(evo.describe())
    print(evo.attack(), "\n")


def test_battle(factory_1: CreatureFactory, factory_2: CreatureFactory):
    print("Testing battle")
    base_1 = factory_1.create_base()
    print(base_1.describe())
    print("vs.")
    base_2 = factory_2.create_base()
    print(base_2.describe())
    print("\nFight!\n")
    print(base_1.attack())
    print(base_2.attack())


if __name__ == "__main__":
    test_factory(FlameFactory())
    test_factory(AquaFactory())
    test_battle(FlameFactory(), AquaFactory())
