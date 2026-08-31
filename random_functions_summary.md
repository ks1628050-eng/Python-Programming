# Summary of Python's `random` Module Functions

This document provides a summary of the most common and useful functions available in Python's `random` module for generating random data.

---

### Functions for Integers

1.  **`random.randint(a, b)`**
    *   **Description**: Returns a random **integer** `N` such that `a <= N <= b`. This is inclusive of both endpoints.
    *   **Example**: `random.randint(1, 10)` can return any integer from 1 to 10.

2.  **`random.randrange(start, stop[, step])`**
    *   **Description**: Returns a randomly selected element from `range(start, stop, step)`. It does **not** include the `stop` number.
    *   **Example**: `random.randrange(1, 10)` can return any integer from 1 to 9.

---

### Functions for Sequences (like lists or strings)

3.  **`random.choice(sequence)`**
    *   **Description**: Returns a single random element from a non-empty sequence (like a list or a tuple).
    *   **Example**: `random.choice(['apple', 'banana', 'cherry'])` will return one of those three strings.

4.  **`random.shuffle(x)`**
    *   **Description**: Shuffles the sequence `x` in place. It modifies the original list and does not return a new one.
    *   **Example**: If `my_list = [1, 2, 3]`, after `random.shuffle(my_list)`, `my_list` could be `[3, 1, 2]`.

5.  **`random.sample(population, k)`**
    *   **Description**: Returns a new list of `k` unique elements chosen from the `population` sequence. The original sequence is not changed.
    *   **Example**: `random.sample(range(100), 5)` returns a list of 5 unique numbers from 0 to 99.

---

### Functions for Real-Valued Numbers (Floats)

6.  **`random.random()`**
    *   **Description**: Returns the next random **floating point number** in the range `[0.0, 1.0)`. It will never be 1.0.

7.  **`random.uniform(a, b)`**
    *   **Description**: Returns a random **floating point number** `N` such that `a <= N <= b`.
    *   **Example**: `random.uniform(1.5, 4.5)` could return `3.14`.

---

### Advanced Distribution Functions

The module also includes functions for more advanced statistical distributions, which are useful for specialized simulations and modeling:

*   `gauss()`: Gaussian distribution.
*   `expovariate()`: Exponential distribution.
*   `triangular()`: Triangular distribution.
*   And many others.

For most beginners, `randint()`, `choice()`, and `random()` are the most important functions to learn first.
