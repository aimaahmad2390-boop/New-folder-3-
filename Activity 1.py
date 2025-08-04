# Ask the user to enter a number
num = input("Enter a number: ")

# Set a counter to 0
count = 0

# Go through each character in the number
for char in num:
    # If the character is a digit (0-9), count it
    if char.isdigit():
        count += 1

# Print the total number of digits
print("Total digits:", count)
