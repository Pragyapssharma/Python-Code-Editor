import tkinter as tk
from tkinter import scrolledtext
import subprocess

# Initialize main application window
root = tk.Tk()
root.title("Python Code Editor with Terminal")
root.geometry("800x600")

# Run Button (Placed at the Top)
run_button = tk.Button(root, text="Run Code", command=lambda: execute_code(), font=("Arial", 12), bg="green", fg="white")
run_button.pack(anchor="ne", padx=10, pady=5)

# Create Code Editor (Positioned Below Run Button)
editor = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Courier", 12))
editor.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

# Create Terminal Output Area (Placed at the Bottom)
terminal = scrolledtext.ScrolledText(root, wrap=tk.WORD, height=10, font=("Courier", 12), bg="black", fg="white")
terminal.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

# Function to Execute Code
def execute_code():
    code = editor.get("1.0", tk.END)
    terminal.delete("1.0", tk.END)  # Clear previous output

    try:
        result = subprocess.run(["python", "-c", code], capture_output=True, text=True)
        terminal.insert(tk.END, result.stdout + result.stderr)
    except Exception as e:
        terminal.insert(tk.END, f"Error: {e}")

# Run Tkinter Main Loop
root.mainloop()