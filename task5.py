# TASK 5

''' 5.In a last new Code block, write a program that prompts the user to enter strings, one at a time. The input
ends when the user just presses "Enter" (so the string entered is empty). Then the program should display
the strings, in lower case, in alphabetical order'''

strings = []

while True:
    user_input = input("Enter a string (press Enter to finish): ")
    if user_input == "":
        break
    strings.append(user_input)

strings_lower = [s.lower() for s in strings]
strings_lower.sort() 

print("Strings in alphabetical order (lower case):")
for s in strings_lower:
    print(s)