from tkinter import *
from tkinter import messagebox  

def click(event):
    global scvalue
    text = event.widget.cget("text")
    
    if text == "=":
        try:
            # Using eval to calculate the value of the expression entered by the user
            value = eval(scvalue.get())
            scvalue.set(value)
        except Exception as e:
            messagebox.showerror("Error", "Invalid Input!")  
            scvalue.set("Error")
    elif text == "C":
        scvalue.set("")  # Simply clear the screen
    else:
        scvalue.set(scvalue.get() + text)  # Add the text of the button clicked to the screen


root = Tk()
root.geometry("622x870")
root.title("Calculator By Kiran")

scvalue = StringVar()
scvalue.set("")  # Set initial value of the screen

# Create the screen entry widget
screen = Entry(root, textvar=scvalue, font="lucida 40 bold", bd=10, relief=SOLID, justify="right")
screen.pack(fill=X, ipadx=8, pady=10, padx=10)

# Button layout
button_texts = [
    ["7", "8", "9", "+"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "*"],
    ["C", "0", "=", "/"]
]

# Creating buttons dynamically
for row in button_texts:
    f = Frame(root, bg="skyblue")
    for text in row:
        b = Button(f, text=text, padx=28, pady=18, font="lucida 35 bold", bd=5, relief=RAISED, fg="blue", bg="white")
        b.pack(side=LEFT, padx=18, pady=5)
        b.bind("<Button-1>", click)  # Bind click event to each button
    f.pack()

root.mainloop()
