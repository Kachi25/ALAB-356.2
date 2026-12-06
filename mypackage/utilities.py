import math

# Function that returns a greeting
def greet(name):
    return f"Hello, {name}! Welcome to Python modules."


# Function that calculates a factorial
def factorial(n):
    if n < 0:
        return "Factorial is not defined for negative numbers."

    return math.factorial(n)
