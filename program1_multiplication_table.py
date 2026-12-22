"""Week 2 - Program 1: Multiplication Table Generator.

Reads any number from the user and prints its multiplication table
from 1 to 10 using a for loop.
"""


def get_number(prompt: str) -> float:
    """Prompt the user repeatedly until a valid numeric value is entered."""
    while True:
        raw_value = input(prompt).strip()
        try:
            return float(raw_value)
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def format_number(value: float) -> str:
    """Format whole numbers without '.0' and avoid trailing decimal zeros."""
    if value.is_integer():
        return str(int(value))
    return f"{value:.4f}".rstrip("0").rstrip(".")


def print_multiplication_table(number: float, limit: int = 10) -> None:
    """Print the multiplication table of `number` from 1 through `limit`."""
    label = format_number(number)
    print(f"\nMultiplication Table of {label}")
    print("-" * 28)

    for multiplier in range(1, limit + 1):
        product = number * multiplier
        print(f"{label} x {multiplier:2d} = {format_number(product)}")


def main() -> None:
    """Run the multiplication table program."""
    print("=== Multiplication Table Generator ===")
    number = get_number("Enter a number: ")
    print_multiplication_table(number)


if __name__ == "__main__":
    main()
