from itertools import combinations
from constants import MIN_COMBINATION_SIZE, MAX_COMBINATION_SIZE


def generate_combinations():
    """Generate the lookup table using Python's built-in combinations function."""
    data = {}

    for k in range(MIN_COMBINATION_SIZE, MAX_COMBINATION_SIZE + 1):
        # Generate all combinations containing exactly k digits.
        for combination in combinations(range(1, 10), k):
            score = sum(combination)  # Sum of the selected digits
            data.setdefault((score, k), []).append(combination)

    return data
