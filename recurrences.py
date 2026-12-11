"""
Implementations of the seven recursive functions in the DAA coursework.
Run: python recurrences.py [n]
The functions return the number of printed values instead of printing them,
so their recursive-call structures can be tested without excessive output.
"""

def decreasing_1(n):
    if n <= 0:
        return 0
    return 1 + decreasing_1(n - 1)


def decreasing_2(n):
    if n <= 0:
        return 0
    return n + decreasing_2(n - 1)


def decreasing_3(n):
    if n <= 0:
        return 0
    # Number of iterations of i = 1, 2, 4, ... while i < n
    work = 0
    i = 1
    while i < n:
        work += 1
        i *= 2
    return work + decreasing_3(n - 1)


def decreasing_4(n):
    if n <= 0:
        return 0
    return 1 + decreasing_4(n - 1) + decreasing_4(n - 1)


def dividing_1(n):
    if n <= 1:
        return 0
    return 1 + dividing_1(n // 2)


def dividing_2(n):
    if n <= 1:
        return 0
    return n + dividing_2(n // 2)


def dividing_3(n):
    if n <= 1:
        return 0
    return n + dividing_3(n // 2) + dividing_3(n // 2)


FUNCTIONS = {
    "decreasing_1": decreasing_1,
    "decreasing_2": decreasing_2,
    "decreasing_3": decreasing_3,
    "decreasing_4": decreasing_4,
    "dividing_1": dividing_1,
    "dividing_2": dividing_2,
    "dividing_3": dividing_3,
}


if __name__ == "__main__":
    import sys

    n = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    if n < 0:
        raise SystemExit("Please provide n >= 0.")

    print(f"Demonstration input: n = {n}")
    for name, function in FUNCTIONS.items():
        print(f"{name}: {function(n)}")
