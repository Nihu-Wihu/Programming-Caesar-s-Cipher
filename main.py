#This program is the starter code for the Programming Caesar's Cipher Project. 
# This code is inspired by Cracking Codes with Python: An Introduction to Building and Breaking Ciphers by Al Sweigart https://www.nostarch.com/crackingcodes (BSD Licensed)

# Global variables
possibleCharacters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 !?."
initialPosition = 0
shiftedPosition = 0

shiftedMessage = ""
runAgain = "yes"


# Run code

# Introduction
print("Welcome! This program will encrypt or decrypt your secret message using the Caesar or Atbash cipher. \n\nWhen creating your message, you may only choose from the following characters: " + possibleCharacters + "\n\nLet's get started!\n")

while runAgain.lower() == "yes" or runAgain.lower() == "y":
    shiftedMessage = ""

    # Receive user input
    cipher = input("Which cipher do you want to use? (caesar/atbash) ")
    initialMessage = input("What is your message? ").upper()
    mode = input("Do you want to encrypt or decrypt? ")

    if cipher.lower() == "caesar":
        maxKey = len(possibleCharacters) - 1
        key = int(input("What is the key? Choose a number from 0 to " + str(maxKey) + ". "))
        while key < 0 or key > maxKey:
            key = int(input("Invalid key. Choose a number from 0 to " + str(maxKey) + ". "))

    # Encrypt or decrypt the message
    for character in initialMessage:
        if character in possibleCharacters:
            initialPosition = possibleCharacters.find(character)
            if cipher.lower() == "caesar":
                if mode.lower() == "encrypt":
                    shiftedPosition = initialPosition + key
                elif mode.lower() == "decrypt":
                    shiftedPosition = initialPosition - key

                if shiftedPosition >= len(possibleCharacters):
                    shiftedPosition = shiftedPosition - len(possibleCharacters)
                elif shiftedPosition < 0:
                    shiftedPosition = shiftedPosition + len(possibleCharacters)
            elif cipher.lower() == "atbash":
                shiftedPosition = (len(possibleCharacters) - 1) - initialPosition

            shiftedMessage = shiftedMessage + possibleCharacters[shiftedPosition]
        else:
            shiftedMessage = shiftedMessage + character

    # Print the shifted message
    print("Your " + mode.lower() + "ed message is: " + shiftedMessage)
    runAgain = input("\nWould you like to run the program again? (yes/no) ")