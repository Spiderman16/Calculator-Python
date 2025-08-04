#this is just a libariry import 
import tkinter as tk
# this is just a definetion for the program 
def calculate_result():
    #this just a floating for the calulation 
    num1 = float(entry_num1.get())
    num2 = float(entry_num2.get())
    operator = operator_var.get()
    #these arre just senerios for the functions if they choose which to do like a calculator
    if operator == '+':
        result = num1 + num2
    elif operator == '-':
        result = num1 - num2
    elif operator == '*':
        result = num1 * num2
    elif operator == '/':
        if num2 != 0:
            result = num1 / num2
        else:
            result = "Error: Division by zero!"
    else:
        result = "Error: Invalid operator"
    #this is just the results after the calculation saying results with the floating numbers 
    label_result.config(text=f"Result: {result}")

app = tk.Tk()
app.title("Math Problems with GUI")

# Widgets for user input
label_num1 = tk.Label(app, text="Number 1:")
label_num1.pack()
entry_num1 = tk.Entry(app)
entry_num1.pack()

label_num2 = tk.Label(app, text="Number 2:")
label_num2.pack()
entry_num2 = tk.Entry(app)
entry_num2.pack()

# Widget for operator selection
operator_var = tk.StringVar()
operator_var.set('+')  # Default operator is addition

operator_choices = ['+', '-', '*', '/']
for operator in operator_choices:
    tk.Radiobutton(app, text=operator, variable=operator_var, value=operator).pack()

# Button to trigger the calculation
calculate_button = tk.Button(app, text="Calculate", command=calculate_result)
calculate_button.pack()

# Label to display the result
label_result = tk.Label(app, text="")
label_result.pack()

app.mainloop()
