import tkinter as tk

PASSWORD = "292929"

def check_password():
    if entry.get() == PASSWORD:
        root.destroy()
    else:
        entry.delete(0, tk.END)

def allow_only_numbers(event):
    if event.char.isdigit() or event.keysym == "BackSpace":
        return
    return "break"   # block other keys

root = tk.Tk()
root.attributes("-fullscreen", True)
root.title("Secure Lock Screen")

label = tk.Label(root, text="Enter Password to Unlock", font=("Arial", 30))
label.pack(pady=50)

entry = tk.Entry(root, show="*", font=("Arial", 25))
entry.pack(pady=20)

entry.bind("<KeyPress>", allow_only_numbers)

button = tk.Button(root, text="Unlock", command=check_password, font=("Arial", 20))
button.pack(pady=20)

root.mainloop()