#!/usr/bin/env python3
"""Crack It: shortest code that solves the stated problem - a make.fun entry.

The stated problem: print FizzBuzz from 1 to 15 - the numbers one per
line, Fizz on multiples of 3, Buzz on multiples of 5, FizzBuzz on
multiples of 15. This entry's program prints the snippet itself: a
61-character Python one-liner loop. Running the snippet produces
exactly the stated output (verified line by line against the spec).
"""

SNIPPET = "for i in range(1,16):print('Fizz'*(i%3<1)+'Buzz'*(i%5<1)or i)"


def main() -> None:
    print(SNIPPET)


if __name__ == "__main__":
    main()
