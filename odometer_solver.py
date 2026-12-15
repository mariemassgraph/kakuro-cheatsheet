from constants import (
    MIN_SCORE,
    MAX_SCORE,
    MIN_COMBINATION_SIZE,
    MAX_COMBINATION_SIZE,
)


def find_combinations(target_score, digits_needed):
    """Generate combinations using an odometer-like algorithm."""
    results = []
    digits = list(range(1, digits_needed + 1))
    max_digits = list(range(10 - digits_needed, 10))

    # Check the first valid increasing combination.
    if sum(digits) == target_score:
        results.append(tuple(digits))

    while True:
        i = digits_needed - 1

        # Move left until a digit can be incremented.
        while i >= 0 and digits[i] == max_digits[i]:
            i -= 1

        if i < 0:
            break

        # Increment the current digit.
        digits[i] += 1

        # Reset all following digits to keep a strictly increasing sequence.
        for j in range(i + 1, digits_needed):
            digits[j] = digits[j - 1] + 1

        if sum(digits) == target_score:
            results.append(tuple(digits))

    return results


def build_combinations():
    """Build the lookup table for all possible scores and combination sizes."""
    data = {}

    # Rows: every possible score from 3 to 45.
    for score in range(MIN_SCORE, MAX_SCORE + 1):
        # Columns: combination sizes from 2 to 9.
        for k in range(MIN_COMBINATION_SIZE, MAX_COMBINATION_SIZE + 1):
            if k * (k + 1) // 2 <= score <= k * (19 - k) // 2:
                # Generate combinations only when the score is mathematically possible.
                data[(score, k)] = find_combinations(score, k)

    return data