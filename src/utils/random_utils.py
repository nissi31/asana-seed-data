import random


def weighted_choice(choices: list, weights: list):
    """
    Returns one element from choices based on weights.
    """
    return random.choices(choices, weights=weights, k=1)[0]


def chance(probability: float) -> bool:
    """
    Returns True with the given probability (0.0 - 1.0).
    """
    return random.random() < probability
