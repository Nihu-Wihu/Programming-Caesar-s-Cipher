# Programming Caesar's Cipher (Girls Who Code Project)

Demo --> https://nihu-wihu.github.io/Programming-Caesar-s-Cipher/

<img width="481" height="415" alt="Screenshot2026-11-3011 01 17AM" src="https://github.com/user-attachments/assets/a67806dd-a236-4e1c-9922-b13654a358aa" />

### How This Builds Upon Previous Courses
This project brings together the core programming and web development skills I learned in earlier Girls Who Code tracks:
- **Logic, Loops, and Conditionals (from my CYOA Game Project):** In my [Choose Your Own Adventure Game](Add-GitHub-Link-Here), I used nested conditionals and variables to track game states and branching paths. This project expands on that logic by combining `for` and `while` loops with index math to shift characters and handle wraparound boundaries across an entire string.

- **Web Development & Hosting (from my Personal Website / HTML & CSS Track):** Using the HTML, CSS, and GitHub Pages deployment skills from my [Web Development Project](Add-GitHub-Link-Here), I wrapped this Python script in **PyScript** so anyone can encrypt and decrypt secret messages directly in their browser.

- **Data Manipulation & User Input:** Building on basic input/output concepts, this program validates user keys, normalizes text with string methods (`.upper()`, `.lower()`, `.find()`), and dynamically supports both **Caesar** and **Atbash** ciphers.

### Project Requirements
This project includes:
- An opening message with the user that describes what the program will do.
- User input for the `initialMessage` (converting input to capital letters), the `key`, and the `mode` (encrypt or decrypt).
- A `for` loop that cycles through each character in the `initialMessage`.
- A conditional statement that allows for multiple word messages.
- A conditional statement to encrypt or decrypt the `initialMessage` based on user input.
- A conditional statement to adjust the position of any wraparound characters.
- Sharing the `shiftedMessage` with the user.

### Extensions
- Added a `while` loop that asks the user whether they would like to run the program again.
- Expanded encryption and decryption support to include numbers (`0-9`) and basic punctuation (`!? .`).
- Implemented **2 ciphers**—the **Caesar cipher** and the **Atbash cipher**—allowing the user to choose between encrypting and decrypting for both.
- Turned this Python program into a live interactive website using **PyScript**, **HTML**, and **CSS** hosted on **GitHub Pages**.

### Attributions
- **Girls Who Code** project.
- This code is inspired by *Cracking Codes with Python: An Introduction to Building and Breaking Ciphers* by Al Sweigart (BSD Licensed).
