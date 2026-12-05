"""
Implementation of a 4-bit ripple-carry adder using full adders
"built" from half adders (with tests and a few conveniences).

CS / CMPE 2210 Computer Organization
Clayton Cafiero <cbcafier@uvm.edu>
2025-09-21
"""

def bits_to_bin(bits):
    """
    Utility function for converting a list of bits
    into a number. Bits should be in ascending order
    of powers of two. This function is based on one
    of the solutions given in the previous homework.
    """
    b = 0
    for bit in bits:
        b = b * 2 + bit
    return b


def half_adder(a, b):
    """
    This is a *half adder*, which takes two single-bit operands
    and returns their sum and carry.
    """
    assert a in [0, 1]  # ensure arguments are 1-bit
    assert b in [0, 1]

    s = (a and not b) or (not a and b)   # XOR
    c = a and b  # AND

    return int(s), int(c)


def full_adder(a, b, c_in):
    """
    Implement a *full adder* using two half adders and an OR gate.
    A full adder adds three one-bit numbers: A, B, and C_in.
    Returns (sum, carry_out)
    """
    assert a in [0, 1]
    assert b in [0, 1]
    assert c_in in [0, 1]

    # First half adder: add A and B
    s1, c1 = half_adder(a, b)

    # Second half adder: add C_in and intermediate sum
    s2, c2 = half_adder(s1, c_in)

    # Final carry out is OR of the two carries
    c_out = c1 or c2

    return int(s2), int(c_out)


def ripple_carry_adder(a, b, show_intermediate=False):
    """
    Implement a 4-bit ripple-carry adder using four full adders.
    Each bit pair (a_i, b_i) adds with the carry from the previous bit.
    Optionally display intermediate carry values for bonus credit.
    """
    assert 15 >= a >= 0
    assert 15 >= b >= 0

    # isolate individual bits of a and b
    a_0 = (a >> 0) & 1
    a_1 = (a >> 1) & 1
    a_2 = (a >> 2) & 1
    a_3 = (a >> 3) & 1

    b_0 = (b >> 0) & 1
    b_1 = (b >> 1) & 1
    b_2 = (b >> 2) & 1
    b_3 = (b >> 3) & 1

    # initial carry in is 0
    c = 0

    # ripple through 4 full adders
    s_0, c = full_adder(a_0, b_0, c)
    if show_intermediate: print(f"After bit 0: Carry = {c}")

    s_1, c = full_adder(a_1, b_1, c)
    if show_intermediate: print(f"After bit 1: Carry = {c}")

    s_2, c = full_adder(a_2, b_2, c)
    if show_intermediate: print(f"After bit 2: Carry = {c}")

    s_3, c = full_adder(a_3, b_3, c)
    if show_intermediate: print(f"After bit 3: Carry = {c}")

    # descending powers of two
    return c, [s_3, s_2, s_1, s_0]


def plus(a, b):
    """
    Demo wrapper for the ripple-carry adder.
    You can pass decimal or binary arguments, but they must
    be numeric and not strings.
    """
    carry, bits = ripple_carry_adder(a, b)
    sum_ = bits_to_bin(bits)
    print(f"Decimal: {a} + {b} = {sum_} carry {carry}.")
    print(f"Binary: {a:04b} + {b:04b} = {sum_:04b} carry {carry}.")
    print()


def get_4bit_input(prompt):
    """
    Ask the user for a 4-bit binary string and validate it.
    Returns the integer value.
    """
    while True:
        user_input = input(prompt).strip()
        if len(user_input) == 4 and all(ch in '01' for ch in user_input):
            return int(user_input, 2)
        else:
            print("Invalid input. Please enter exactly four binary digits (e.g., 0101).")


def user_interaction():
    """
    Interactive mode for user input and output.
    Displays binary and decimal results, as well as bonus details.
    """
    print("\n--- 4-BIT RIPPLE-CARRY ADDER ---")
    print("Enter two 4-bit binary numbers (e.g., 0110, 1011)")
    a = get_4bit_input("Enter first 4-bit operand (A): ")
    b = get_4bit_input("Enter second 4-bit operand (B): ")

    carry, bits = ripple_carry_adder(a, b, show_intermediate=True)
    sum_ = bits_to_bin(bits)

    print("\nRESULTS:")
    print(f"Binary:  {a:04b} + {b:04b} = {sum_:04b} (carry out = {carry})")
    print(f"Decimal: {a} + {b} = {sum_} (carry out = {carry})")



if __name__ == '__main__':

    # DON'T MODIFY ANY OF THE CODE BELOW

    # test against truth table for half adder
    assert half_adder(0, 0) == (0, 0)
    assert half_adder(0, 1) == (1, 0)
    assert half_adder(1, 0) == (1, 0)
    assert half_adder(1, 1) == (0, 1)

    # test against truth table for full adder
    assert full_adder(0, 0, 0) == (0, 0)
    assert full_adder(0, 0, 1) == (1, 0)
    assert full_adder(0, 1, 0) == (1, 0)
    assert full_adder(0, 1, 1) == (0, 1)
    assert full_adder(1, 0, 0) == (1, 0)
    assert full_adder(1, 0, 1) == (0, 1)
    assert full_adder(1, 1, 0) == (0, 1)
    assert full_adder(1, 1, 1) == (1, 1)

    # tests for ripple-carry adder (without carry out / overflow)
    assert ripple_carry_adder(0b0000, 0b0000) == (0, [0, 0, 0, 0])
    assert ripple_carry_adder(0b0001, 0b0000) == (0, [0, 0, 0, 1])
    assert ripple_carry_adder(0b0000, 0b0001) == (0, [0, 0, 0, 1])
    assert ripple_carry_adder(0b0001, 0b0001) == (0, [0, 0, 1, 0])
    assert ripple_carry_adder(0b0010, 0b0010) == (0, [0, 1, 0, 0])
    assert ripple_carry_adder(0b0100, 0b0100) == (0, [1, 0, 0, 0])
    assert ripple_carry_adder(0b0011, 0b0011) == (0, [0, 1, 1, 0])
    assert ripple_carry_adder(0b0101, 0b0101) == (0, [1, 0, 1, 0])
    assert ripple_carry_adder(0b0111, 0b0111) == (0, [1, 1, 1, 0])
    assert ripple_carry_adder(0b1000, 0b0111) == (0, [1, 1, 1, 1])
    assert ripple_carry_adder(0b1010, 0b0101) == (0, [1, 1, 1, 1])
    assert ripple_carry_adder(0b0110, 0b0110) == (0, [1, 1, 0, 0])

    # tests for ripple-carry adder (with carry out / overflow)
    assert ripple_carry_adder(0b1111, 0b0001) == (1, [0, 0, 0, 0])
    assert ripple_carry_adder(0b1110, 0b1110) == (1, [1, 1, 0, 0])
    assert ripple_carry_adder(0b0111, 0b1100) == (1, [0, 0, 1, 1])
    assert ripple_carry_adder(0b1001, 0b1001) == (1, [0, 0, 1, 0])
    assert ripple_carry_adder(0b1111, 0b1111) == (1, [1, 1, 1, 0])

    # If all tests passed, give a little demo
    plus(0, 0)
    plus(1, 1)
    plus(3, 5)
    plus(7, 7)
    plus(10, 10)
    plus(9, 6)
    plus(12, 9)
    plus(15, 15)
    
    user_interaction()
