"""
Half Adder in Python
Author: Syeda Samia Qurratulain
"""

def half_adder(a, b):
    """Returns Sum and Carry for two binary inputs."""
    if a not in (0, 1) or b not in (0, 1):
        raise ValueError("Inputs must be 0 or 1")

    sum_bit = a ^ b
    carry = a & b
    return sum_bit, carry


def display_truth_table():
    print("Half Adder Truth Table")
    print("----------------------")
    print("A B | Sum Carry")

    for a in [0, 1]:
        for b in [0, 1]:
            s, c = half_adder(a, b)
            print(f"{a} {b} |  {s}    {c}")


if __name__ == "__main__":
    display_truth_table()