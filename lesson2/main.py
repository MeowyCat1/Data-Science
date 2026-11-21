'''Generate a random array of 10 numbers between 1 and 50.

Find:

Maximum value

Minimum value

Sorted array

Reshape the array into a 2×5 matrix.

Sort each row independently.'''

import numpy as np

generator = np.random.default_rng()

numbers = generator.integers(1, 51, 10)

print(f"Array of integers: {numbers}")

print(f"Largest number: {numbers.max()}")

print(f"Smallest number: {numbers.min()}")

sortednumbers = numbers.copy()

sortednumbers.sort()
print(f"Sorted array: {sortednumbers}")

reshaped = numbers.reshape((5,2))
print(reshaped)

reshaped.sort()
print(reshaped)
