
# Requires colorama; install with: pip install colorama

from colorama import Fore, Style, init

# Initialize Colorama
init(autoreset=True)

# Print colored messages
print(Fore.GREEN + "Success! Colorama is working.")

print(Fore.YELLOW + "This is a yellow message.")

print(Fore.CYAN + "This is a cyan message.")

print(Style.RESET_ALL + "Color formatting has been reset.")
