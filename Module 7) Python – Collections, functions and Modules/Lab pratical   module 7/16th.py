#  9. Modules
# Write a Python program to generate random numbers using the random module.

import random

# Generating a random integer between 1 and 100
print("Random Integer (1 to 100):", random.randint(1, 100))

# Generating a random float between 0 and 1
print("Random Float (0 to 1):", random.random())

# Generating a random choice from a list
numbers = [10, 20, 30, 40, 50]
print("Random Choice from list:", random.choice(numbers))
