# Program description goes here
# Updated on: 12/2/2025
# Updated by: Adahan
#
#
# Document what the following lines of code do here
# Import everything from the Tkinter module so we can create a graphical user interface (GUI).
from tkinter import *

# Create the main window of the program and give it a title.
root = Tk()
root.title("Simple Calculator")

# Document what the following lines of code do here
# Create an Entry widget (text box) where numbers and results will appear.
# width defines how large the box is, and borderwidth makes the outline thicker.
# grid() places the widget at the top row, spanning 3 columns, with padding around it.
e = Entry(root, width=35, borderwidth=5)
e.grid(row=0, column=0, columnspan=3, padx=10, pady=10)

# Document what the following lines of code do here
# Function that runs when a number button is pressed.
# It gets the current value displayed, deletes the old entry, and replaces it
# with the old value plus the new digit, allowing multi-digit numbers.
def button_click(number):
    current = e.get()
    e.delete(0, END)
    e.insert(0, str(current) + str(number))

# Document what the following lines of code do here
# Clears the calculator display by deleting all text in the Entry widget.
def button_clear():
    e.delete(0, END)

# Document what the following lines of code do here
# Stores the first number and the selected operator (+, -, *, /) for use when "=" is pressed.
def button_operator(operator):
    first_number = e.get()             # Get the number currently displayed
    global f_num                       # Make the variable accessible outside this function
    global num_operator                # Store which math operator was chosen
    f_num = int(first_number)          # Convert entered text into an integer
    num_operator = operator            # Save the operator for later
    e.delete(0, END)                   # Clear the screen for the next input

# Document what the following lines of code do here
#
# This function is the heart of the calculator. It handles computing the final result.
# Line-by-line:
# 1. Get the second number entered by the user.
# 2. Clear the display so we can show a result.
# 3. Check which operator was chosen.
# 4. Perform the correct math operation.
# 5. Insert the result back into the display.
def button_equal():
    second_number = e.get()            # Get the second value entered
    e.delete(0, END)                   # Clear the display

    if num_operator == '+':            # If user selected addition
        e.insert(0, f_num + int(second_number))
    elif num_operator == '*':          # If user selected multiplication
        e.insert(0, f_num * int(second_number))
    elif num_operator == '/':          # If user selected division
        e.insert(0, f_num / int(second_number))
    elif num_operator == '-':          # If user selected subtraction
        e.insert(0, f_num - int(second_number))
    else:                              # If something unexpected happens
        e.insert(0, "Invalid!!!")

# Document what the following lines of code do here
#
# The following lines create each button in the calculator.
# A Lambda function is used to pass the correct number or operator into the function
# because button_click() and button_operator() require arguments.
button_1 =  Button(root, text="1", padx=40, pady=20, command=lambda: button_click(1))
button_2 =  Button(root, text="2", padx=40, pady=20, command=lambda: button_click(2))
button_3 =  Button(root, text="3", padx=40, pady=20, command=lambda: button_click(3))
button_4 =  Button(root, text="4", padx=40, pady=20, command=lambda: button_click(4))
button_5 =  Button(root, text="5", padx=40, pady=20, command=lambda: button_click(5))
button_6 =  Button(root, text="6", padx=40, pady=20, command=lambda: button_click(6))
button_7 =  Button(root, text="7", padx=40, pady=20, command=lambda: button_click(7))
button_8 =  Button(root, text="8", padx=40, pady=20, command=lambda: button_click(8))
button_9 =  Button(root, text="9", padx=40, pady=20, command=lambda: button_click(9))
button_0 =  Button(root, text="0", padx=40, pady=20, command=lambda: button_click(0))

button_add =  Button(root, text="+", padx=39, pady=20, command=lambda: button_operator("+"))
button_equal =  Button(root, text="   =   ", padx=79, pady=20, command=button_equal)
button_clear =  Button(root, text="Clear", padx=79, pady=20, command=button_clear)

# Document what the following lines of code do here
# These buttons are for subtraction, multiplication, and division.
# Lambda functions pass the correct operator symbol into button_operator().
button_subtract =  Button(root, text="-", padx=40, pady=20, command=lambda: button_operator("-"))
button_multiply =  Button(root, text="*", padx=40, pady=20, command=lambda: button_operator("*"))
button_divide =  Button(root, text="/", padx=40, pady=20, command=lambda: button_operator("/"))

# Document what the following lines of code do here
# These lines position each button on the calculator using the grid system.
button_1.grid(row=3, column=0)
button_2.grid(row=3, column=1)
button_3.grid(row=3, column=2)

button_4.grid(row=2, column=0)
button_5.grid(row=2, column=1)
button_6.grid(row=2, column=2)

button_7.grid(row=1, column=0)
button_8.grid(row=1, column=1)
button_9.grid(row=1, column=2)

button_0.grid(row=4, column=0)
button_add.grid(row=5, column=0)
button_equal.grid(row=5, column=1, columnspan=2)
button_clear.grid(row=4, column=1, columnspan=2)

button_subtract.grid(row=6, column=0)
button_multiply.grid(row=6, column=1)
button_divide.grid(row=6, column=2)

# Document what the following line of code do here
# This line starts the Tkinter event loop which keeps the window open
# and allows the program to respond to button clicks.
root.mainloop()