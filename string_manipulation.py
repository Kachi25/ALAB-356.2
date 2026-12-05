# Ask the user to enter a sentence
sentence = input("Enter a sentence: ")

# Convert sentence to uppercase
print("Uppercase:", sentence.upper())

# Reverse the sentence
print("Reversed:", sentence[::-1])

# Count the vowels
vowels = "aeiouAEIOU"
count = 0

for letter in sentence:
    if letter in vowels:
        count += 1

print("Number of vowels:", count)

# Replace spaces with hyphens
modified = sentence.replace(" ", "-")
print("Hyphenated:", modified)