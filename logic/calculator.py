import math
from collections import Counter
from typing import List, Dict, Union


Number = Union[int, float]


def parse_numbers(raw_input: str, allow_float: bool = True) -> Dict:
    """
    Extract valid numbers from user input.
    Supports spaces and commas.
    """
    numbers = []
    invalid_tokens = []

    tokens = raw_input.replace(",", " ").split()

    for token in tokens:
        try:
            value = float(token) if allow_float else int(token)
            numbers.append(value)
        except ValueError:
            invalid_tokens.append(token)

    return {
        "numbers": numbers,
        "invalid_tokens": invalid_tokens
    }


def filter_numbers(
    numbers: List[Number],
    min_value: Number | None = 0,
    max_value: Number | None = None
) -> List[Number]:
    """
    Filter numbers based on min and max range.
    """
    filtered = []

    for num in numbers:
        if min_value is not None and num < min_value:
            continue
        if max_value is not None and num > max_value:
            continue
        filtered.append(num)

    return filtered


def calculate_statistics(numbers: List[Number]) -> Dict:
    """
    Calculate advanced statistics.
    """
    if not numbers:
        return {
            "count": 0,
            "sum": 0,
            "min": None,
            "max": None,
            "average": 0,
            "median": None,
            "mode": None,
            "variance": 0,
            "std_dev": 0
        }

    numbers_sorted = sorted(numbers)
    count = len(numbers)
    total = sum(numbers)
    avg = total / count

    # Median
    mid = count // 2
    median = (
        numbers_sorted[mid]
        if count % 2 != 0
        else (numbers_sorted[mid - 1] + numbers_sorted[mid]) / 2
    )

    # Mode
    freq = Counter(numbers)
    mode = freq.most_common(1)[0][0]

    # Variance & Std Dev
    variance = sum((x - avg) ** 2 for x in numbers) / count
    std_dev = math.sqrt(variance)

    return {
        "count": count,
        "sum": round(total, 2),
        "min": min(numbers),
        "max": max(numbers),
        "average": round(avg, 2),
        "median": median,
        "mode": mode,
        "variance": round(variance, 2),
        "std_dev": round(std_dev, 2)
    }


def process_input(user_input: str, config: Dict | None = None) -> Dict:
    """
    Main service-layer function.
    """
    config = config or {}

    parsed = parse_numbers(
        user_input,
        allow_float=config.get("allow_float", True)
    )

    valid_numbers = filter_numbers(
        parsed["numbers"],
        min_value=config.get("min_value", 0),
        max_value=config.get("max_value")
    )

    stats = calculate_statistics(valid_numbers)

    return {
        "parsed_numbers": parsed["numbers"],
        "valid_numbers": valid_numbers,
        "invalid_tokens": parsed["invalid_tokens"],
        "stats": stats
    }
