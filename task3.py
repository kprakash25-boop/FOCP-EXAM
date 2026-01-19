#TASK 3

''' 3. In a Code block in your Notebook, write code that prompts the user to enter an integer, which represents a
mark on an exam. The program should display whether the mark is a pass, where the mark needed to pass is
40 or more. Assume the "Happy Path", so that the user will always enter an integer. '''

mark = int(input("Enter the exam mark: ")) # it take input from user

if mark >= 40:
    print("Pass")
else:
    print("Fail")
