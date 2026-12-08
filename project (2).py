import tkinter as tk
from tkinter import filedialog, messagebox

# Main window
root = tk.Tk()
root.title("Text Editor")
root.geometry("800x600")

# Create text area
text = tk.Text(
    root,
    wrap=tk.WORD,
    font=("Helvetica", 12)
)
text.pack(expand=True, fill=tk.BOTH)

# Functions
def new_file():
    text.delete(1.0, tk.END)

def open_file():
    file_path = filedialog.askopenfilename(
        defaultextension=".txt",
        filetypes=[("Text files", "*.txt")]
    )
    if file_path:
        with open(file_path, "r", ) as file:
            text.delete(1.0, tk.END)
            text.insert(tk.END, file.read())

def save_file():
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text files", "*.txt")]
    )
    if file_path:
        with open(file_path, "w") as file:
            file.write(text.get(1.0, tk.END))
        messagebox.showinfo("File saved successfully")

# Menu bar
menu = tk.Menu(root)
root.config(menu=menu)

file_menu = tk.Menu(root)
menu.add_cascade(label="File", menu=file_menu)

file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)

# Start and keep the window open
root.mainloop()