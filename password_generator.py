import random
import string
import tkinter as tk

def generate_password():
    name = name_entry.get()
    length = int(length_entry.get())

    chars = string.ascii_letters + string.digits + string.punctuation

    password = name 
    while len(password) < length:
        password +=random.choice(chars)

    password = password[:length]
    result_label.config(text=password)

def save_password():
    password = result_label.cget("text")

    with open("password.txt", "a") as file:
        file.write(password + "\n")

def cancel_password():
    with open("password.txt", "w") as file:
        pass

root = tk.Tk()
root.title("Password Generator")
root.geometry("500x400")

tk.Label(root, text="Name").pack()

name_entry = tk.Entry(root)
name_entry.pack()

tk.Label(root, text="Password Length").pack()

length_entry = tk.Entry(root)
length_entry.pack()

generate_button = tk.Button(root, text="Generate Password", command=generate_password)
generate_button.pack(pady=10)

save_button = tk.Button(root, text="Save", command=save_password)
save_button.pack()

delete_button = tk.Button(root, text="Delete_password", command=cancel_password)
delete_button.pack()

close_button = tk.Button(root, text="Close", command=root.destroy)
close_button.pack()

result_label = tk.Label(root, text="")
result_label.pack()

root.mainloop()