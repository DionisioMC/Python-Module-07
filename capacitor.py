from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex1.capabilities import HealCapability, TransformCapability
from typing import cast


def test_healing(factory: HealingCreatureFactory):
    print("Testing Creature with healing capability")
    print("base:")
    base = factory.create_base()
    print(base.describe())
    print(base.attack())
    print(cast(HealCapability, base).heal())
    print("evolved:")
    evo = factory.create_evolved()
    print(evo.describe())
    print(evo.attack())
    print(cast(HealCapability, evo).heal())


def test_transform(factory: TransformCreatureFactory):
    print("\nTesting Creature with transform capability")
    print("base:")
    base = factory.create_base()
    print(base.describe())
    print(base.attack())
    print(cast(TransformCapability, base).transform())
    print(base.attack())
    print(cast(TransformCapability, base).revert())
    print("evolved:")
    evo = factory.create_evolved()
    print(evo.describe())
    print(evo.attack())
    print(cast(TransformCapability, evo).transform())
    print(evo.attack())
    print(cast(TransformCapability, evo).revert())


if __name__ == "__main__":
    test_healing(HealingCreatureFactory())
    test_transform(TransformCreatureFactory())
