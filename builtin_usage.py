
import math
import random
import platform

# Generate a random number between 1 and 100
random_number = random.randint(1, 100)

# Calculate the square root and round it down
square_root = math.sqrt(random_number)
floored_square_root = math.floor(square_root)

# Get operating system and Python version
operating_system = platform.system()
python_version = platform.python_version()

# Print the results
print("Random Number:", random_number)
print("Square Root (floored):", floored_square_root)
print("Operating System:", operating_system)
print("Python Version:", python_version)
