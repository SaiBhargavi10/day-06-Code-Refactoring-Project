def parse_numbers(raw_input: str) -> list[int]:
    """
    Extract valid integers from user input.
    Invalid values are ignored safely.
    """
    numbers = []

    for value in raw_input.split():
        try:
            numbers.append(int(value))
        except ValueError:
            continue

    return numbers


def filter_non_negative(numbers: list[int]) -> list[int]:
    """
    Keep only non-negative numbers.
    """
    return [num for num in numbers if num >= 0]


def calculate_statistics(numbers: list[int]) -> dict:
    """
    Calculate statistics for a list of numbers.
    """
    if not numbers:
        return {
            "count": 0,
            "sum": 0,
            "min": None,
            "max": None,
            "average": 0
        }

    return {
        "count": len(numbers),
        "sum": sum(numbers),
        "min": min(numbers),
        "max": max(numbers),
        "average": round(sum(numbers) / len(numbers), 2)
    }


def process_input(user_input: str) -> dict:
    """
    Main service-layer function.
    """
    parsed_numbers = parse_numbers(user_input)
    valid_numbers = filter_non_negative(parsed_numbers)
    stats = calculate_statistics(valid_numbers)

    return {
        "parsed_numbers": parsed_numbers,
        "valid_numbers": valid_numbers,
        "stats": stats
    }
