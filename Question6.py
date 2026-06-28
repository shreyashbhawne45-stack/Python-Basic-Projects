import random
import math

unique_numbers = set()

print("Enter 10 different numbers:")
while len(unique_numbers) < 10:
    try:
        n = float(input("Enter number: "))
        unique_numbers.add(n)
    except ValueError:
        print("Invalid number. Please enter digits.")

# Convert set to tuple
numbers_tuple = tuple(unique_numbers)
print("Tuple of numbers:", numbers_tuple)

# Pick 3 random elements from the tuple
random_picks = random.sample(numbers_tuple, 3)
print("3 Random choices:", random_picks)

# Math calculation
total_sum = sum(numbers_tuple)
if total_sum >= 0:
    square_root = math.sqrt(total_sum)
    print("Square root of the sum:", square_root)
else:
    print("Sum is negative, cannot calculate square root.")