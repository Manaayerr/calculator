import tkinter as tk

# Window
root = tk.Tk()
root.title("Pink Calculator")
root.geometry("300x400")
root.configure(bg="#FFC0CB")  # Pink background

# Display
display = tk.Entry(
    root,
    font=("Arial", 20),
    justify="right",
    bd=5
)
display.pack(fill="both", padx=10, pady=10)

# Function
def click(value):
    display.insert(tk.END, value)

def clear():
    display.delete(0, tk.END)

def calculate():
    try:
        result = eval(display.get())
        display.delete(0, tk.END)
        display.insert(0, result)
    except:
        display.delete(0, tk.END)
        display.insert(0, "Error")

# Buttons
buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", ".", "=", "+"
]

frame = tk.Frame(root, bg="#FFC0CB")
frame.pack()

row = 0
col = 0

for button in buttons:
    if button == "=":
        cmd = calculate
    else:
        cmd = lambda b=button: click(b)

    tk.Button(
        frame,
        text=button,
        width=5,
        height=2,
        font=("Arial", 14),
        bg="#FFB6C1",
        activebackground="#FF69B4",
        command=cmd
    ).grid(row=row, column=col, padx=5, pady=5)

    col += 1
    if col > 3:
        col = 0
        row += 1

# Clear button
tk.Button(
    root,
    text="Clear",
    font=("Arial", 14),
    bg="#FF69B4",
    fg="white",
    command=clear
).pack(pady=10)

root.mainloop()