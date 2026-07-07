from collections.abc import Callable


def mage_counter() -> Callable:
    count = 0
    def counter() -> int:
        nonlocal count
        count += 1
        return count
    return counter


def spell_accumulator(initial_power: int) -> Callable:
    total_power = initial_power
    def power_accumulator(amount: int) -> int:
        nonlocal total_power
        total_power += amount
        return total_power
    return power_accumulator


def enchantment_factory(enchantment_type: str) -> Callable:
    def enchant(item: str) -> str:
        return f"{enchantment_type} {item}"
    return enchant


def memory_vault() -> dict[str, Callable]:
    memories = {}
    def store(key: str, value: int) -> None:
        memories[key] = value
    def recall(key: str) -> str:
        return memories.get(key, "Memory not found")
    return {
        "store":store,
        "recall":recall
    }