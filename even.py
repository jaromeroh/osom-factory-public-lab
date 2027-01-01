"""Suma los números pares de una lista de enteros."""
import json
import sys


def sum_even(values):
    if not isinstance(values, list) or any(type(value) is not int for value in values):
        raise ValueError("Se espera una lista de enteros.")
    return sum(value for value in values if value % 2 == 0)


if __name__ == "__main__":
    try:
        print(sum_even(json.load(sys.stdin)))
    except ValueError:
        print("invalid")
