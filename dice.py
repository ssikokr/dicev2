import random
import time
import os

# --- Styling (ANSI escape codes for terminal colors) ---
class Style:
    RESET = "\033[0m"   # Reset all styles
    BOLD = "\033[1m"    # Bold text
    CYAN = "\033[96m"   # Cyan color (used for UI elements)
    GREEN = "\033[92m"  # Green (used for results)
    YELLOW = "\033[93m" # Yellow (used for prompts/animation)
    RED = "\033[91m"    # Red (used for exit/final messages)


# Clears the terminal screen for a cleaner UI experience
def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


# Generates an ASCII representation of a die face (1–6)
def render_die(value: int) -> str:
    # Mapping of die values to their visual layouts
    faces = {
        1: ["|     |", "|  o  |", "|     |"],
        2: ["|o    |", "|     |", "|    o|"],
        3: ["|o    |", "|  o  |", "|    o|"],
        4: ["|o   o|", "|     |", "|o   o|"],
        5: ["|o   o|", "|  o  |", "|o   o|"],
        6: ["|o   o|", "|o   o|", "|o   o|"],
    }

    # Border for the die
    border = "+-----+"

    # Combine border and face lines into a single string
    die = "\n".join([border, *faces[value], border])

    # Apply color styling before returning
    return f"{Style.CYAN}{die}{Style.RESET}"


# Simple animation to simulate dice rolling
def animate_roll():
    print(f"{Style.YELLOW}Rolling", end="", flush=True)

    # Print dots with delay to create animation effect
    for _ in range(3):
        time.sleep(0.3)
        print(".", end="", flush=True)

    print(Style.RESET)  # Reset styling after animation


# Displays how many times each number has been rolled
def show_history(history_data: dict[int, int]) -> None:
    print(f"\n{Style.BOLD}--- Roll History ---{Style.RESET}")

    # Loop through each die value and its count
    for number, count in history_data.items():
        # Create a simple bar graph using block characters
        bar = "_" * count
        print(f"{Style.GREEN}{number}:{Style.RESET} {bar} ({count})")

    print(f"{Style.BOLD}--------------------{Style.RESET}")


# Main application loop
def start_advanced_roller() -> None:
    # Dictionary to track how many times each number appears
    roll_history = {i: 0 for i in range(1, 7)}

    total_rolls = 0  # Counter for total number of rolls

    clear_screen()
    print(f"{Style.BOLD}{Style.CYAN} Advanced Dice Roller {Style.RESET}")

    # Continuous loop until user exits
    while True:
        print(f"\n{Style.BOLD}Total rolls:{Style.RESET} {total_rolls}")

        # User input for controlling the program
        user_choice = input(
            f"{Style.YELLOW}[Enter]=Roll | h=History | quit=Exit → {Style.RESET}"
        ).lower()

        # Exit condition
        if user_choice == "quit":
            print(f"\n{Style.RED}Final Stats:{Style.RESET}")
            show_history(roll_history)
            print(f"{Style.CYAN}Goodbye!{Style.RESET}")
            break

        # Show roll history without rolling
        if user_choice == "h":
            show_history(roll_history)
            continue

        # Simulate rolling animation
        animate_roll()

        # Generate a random die value between 1 and 6
        result = random.randint(1, 6)

        # Update counters
        total_rolls += 1
        roll_history[result] += 1

        # Display result and visual die
        print(f"\n{Style.BOLD}You rolled:{Style.GREEN} {result}{Style.RESET}")
        print(render_die(result))


# Entry point check (ensures script runs only when executed directly)
if __name__ == "__main__":
    start_advanced_roller()