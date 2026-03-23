# 🎲 Advanced Dice Roller

A simple but visually enhanced **command-line dice roller** built in Python. This project simulates rolling a six-sided die with added features like animations, colored output, and roll tracking.

---

## 📌 Features

*  **ASCII Dice Rendering** – Displays a visual representation of each roll
* **Colored Terminal Output** – Uses ANSI escape codes for a better user experience
* **Rolling Animation** – Simulates the feeling of rolling a die
* **Roll History Tracker** – Keeps count of how many times each number appears
   **Clean Interface** – Clears the terminal for a more polished UI

---

## 🛠️ Requirements

* Python 3.x
* Works on:

  * Windows (CMD, PowerShell)
  * macOS Terminal
  * Linux Terminal


## 📊 Example Output

```
Advanced Dice Roller

Total rolls: 3
[Enter]=Roll | h=History | quit=Exit →

Rolling...

You rolled: 5

+-----+
|o   o|
|  o  |
|o   o|
+-----+
```

---

## 🧠 How It Works

* `random.randint(1, 6)` generates a random dice roll
* A dictionary tracks how many times each number is rolled
* ASCII art is used to visually display the dice face
* ANSI escape codes provide color styling in the terminal
* A loop keeps the program running until the user exits

## 📄 License

This project is open-source and free to use for learning and personal projects.

---

## 👨‍💻 Author

Developed as a beginner-friendly Python project to demonstrate:

* Control flow
* Data structures (dictionaries)
* Terminal UI enhancements

---
