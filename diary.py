
# Diary Entry Program

import os
import datetime

filename = "diary.txt"

# Check if the diary file exists
if not os.path.exists(filename):
    with open(filename, "w") as file:
        print("New diary file created.")

try:
    # Ask the user for a diary entry
    entry = input("Enter your diary entry: ")

    # Get the current date and time
    timestamp = datetime.datetime.now()

    # Format the diary entry
    diary_entry = f"\n{timestamp}\n{entry}\n"

    # Append the entry to the diary file
    with open(filename, "a") as file:
        file.write(diary_entry)

    print("\nDiary entry saved successfully!")

    # Read and display all diary entries
    with open(filename, "r") as file:
        content = file.read()

    print("\n--- Your Diary Entries ---")
    print(content)

except OSError as error:
    print(f"File operation error: {error}")

except Exception as error:
    print(f"An unexpected error occurred: {error}")
