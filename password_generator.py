import secrets
import string
import random
from tkinter import *
from tkinter import ttk
from tkinter import messagebox


def generate_password():
    try:
        password_len = int(length_entry.get())
        if password_len <= 0:
            messagebox.showerror("Error", "Length should be more than 0")
            return
    except ValueError:
        messagebox.showerror("Error", "Enter correct number")
        return
    
    
    letters = string.ascii_letters
    password_chars = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase)
    ]
    if usedigits.get():
        password_chars.append(secrets.choice(string.digits))
        letters += string.digits
    if usesymbols.get():
        password_chars.append(secrets.choice(string.punctuation))
        letters += string.punctuation


    password_chars += [secrets.choice(letters) for _ in range(password_len - len(password_chars))]
    random.shuffle(password_chars)
    password = ''.join(password_chars)

    result_entry.delete(0, END)
    result_entry.insert(0, password)


root = Tk()
root.title("PASSWORD GENERATOR")

button_style = ttk.Style()
button_style.configure('generate.TButton', font=('Verdana',9,'bold'),foreground='black',background="#121212", padding=3)
button_style.map('generate.TButton',background=[("active", "#29234B")])

ttk.Label(root, text="Password length:").grid(row=0, column=0, padx=10, pady=10)
length_entry = ttk.Entry(root)
length_entry.grid(row=0, column=1, padx=10, pady=10)
length_entry.insert(0, "16")

usedigits = BooleanVar(value=True)
usesymbols = BooleanVar(value=True)
ttk.Checkbutton(root, text='Use numbers', variable=usedigits).grid(row=1, column=0, padx=10, columnspan=2, sticky="w")
ttk.Checkbutton(root, text='Use special symbols', variable=usesymbols).grid(row=2, column=0, padx=10, columnspan=2, sticky="w")


generate_btn = ttk.Button(root, text="Generate", style='generate.TButton', command=generate_password, cursor='hand2')
generate_btn.grid(row=3, column=0, columnspan=2, pady=10)

result_entry = ttk.Entry(root, width=55)
result_entry.grid(row=4, column=0, columnspan=2, padx=10, pady=10)

root.mainloop()
