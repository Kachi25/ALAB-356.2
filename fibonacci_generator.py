
# Fibonacci Generator

def gen_fibonacci(n):
    a = 0
    b = 1

    for i in range(n):
        yield a

        # Calculate the next Fibonacci number
        a, b = b, a + b


# Test the generator
print("Fibonacci Sequence:")

for number in gen_fibonacci(10):
    print(number)
