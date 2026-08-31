"""Given a sequence of integer numbers ending with the number 0.
Determine the length of the widest fragment where all the elements are equal to each other.

Reads integers from standard input until 0 is encountered (0 is not part of the sequence).
Prints a single integer: the length of the longest run of equal consecutive numbers.

Examples:
  input: 1 1 2 2 2 3 0  -> output: 3
  input: 0                -> output: 0
"""

def widest_equal_fragment_length():
    max_len = 0
    current_len = 0
    prev = None

    while True:
        try:
            # Read next integer from input (no prompt to keep piping/tests simple)
            x = int(input())
        except EOFError:
            # End of input (shouldn't normally happen if 0 terminates), stop reading
            break
        if x == 0:
            break
        if prev is None or x != prev:
            # start a new run
            current_len = 1
            prev = x
        else:
            current_len += 1
        if current_len > max_len:
            max_len = current_len

    return max_len


if __name__ == "__main__":
    result = widest_equal_fragment_length()
    print(result)

























    

    







