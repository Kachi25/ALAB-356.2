# Function to validate age
def validate_age(age):
    if age < 0 or age > 120:
        raise ValueError("Age must be between 0 and 120.")

# Ask the user for their age
try:
    age = int(input("Enter your age: "))

    validate_age(age)

    print("Age accepted!")

except ValueError as error:
    print("Error:", error)