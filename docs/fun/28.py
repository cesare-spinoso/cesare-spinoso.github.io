#!/bin/python3

def sum_squared_digits(n: int) -> int:
    return sum(int(digit) ** 2 for digit in str(n))

def get_happy_sequence(n: int) -> list:
    sum_square = None
    sum_square_digits = []
    for _ in range(10):
        sum_square = sum_squared_digits(n)
        if sum_square == 1:
            return sum_square_digits + [1]
        if sum_square in sum_square_digits:
            sum_square_digits.append(sum_square)
            return [f"*{x}" if x == sum_square else x for x in sum_square_digits]
        sum_square_digits.append(sum_square)
        n = sum_square
    return sum_square_digits

if __name__ == "__main__":
    for i in range(1, 100):
        happy_sequence = get_happy_sequence(i)
        if happy_sequence[-1] == 1:
            print(f"{i} is a happy number with sequence: {happy_sequence}")
        else:
            print(f"{i} is not a happy number with sequence: {happy_sequence}")