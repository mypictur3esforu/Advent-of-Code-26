
#!/usr/bin/env python3
# inputhandler.py
# Small GUI to accept user input via text field or by loading a file.

import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
from pathlib import Path

from solve import solve


def process_input(text: str):
    """Process the input using the solve module."""
    # try:
    solve.solve(text)
    # except Exception as e:
    #     messagebox.showerror("Error", f"Could not process input:\n{e}")


def load_file_into_text(widget: scrolledtext.ScrolledText):
    """Open a file and load its contents into the text widget."""
    path = filedialog.askopenfilename(title="Open input file")

    if not path:
        return

    loadTextFromFile(path, widget)


def loadTextFromFile(path, widget: scrolledtext.ScrolledText):
    """Load file contents into the text widget."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = f.read()

    except Exception as e:
        messagebox.showerror("Error", f"Could not read file:\n{e}")
        return

    widget.delete("1.0", tk.END)
    widget.insert("1.0", data)


def save_text_to_file(widget: scrolledtext.ScrolledText):
    """Save text widget contents to a file."""
    path = filedialog.asksaveasfilename(
        title="Save input as",
        defaultextension=".txt",
        filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
    )

    if not path:
        return

    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(widget.get("1.0", tk.END).rstrip("\n"))

    except Exception as e:
        messagebox.showerror("Error", f"Could not save file:\n{e}")
        return

    messagebox.showinfo("Saved", f"Saved to {path}")


def default_input(widget: scrolledtext.ScrolledText):
    """Load inputs.txt from the same directory as this script."""
    path = Path(__file__).parent / "inputs.txt"
    loadTextFromFile(path, widget)


def main():
    root = tk.Tk()
    root.title("Input Handler")
    root.geometry("700x500")

    # Input text area
    txt = scrolledtext.ScrolledText(
        root,
        wrap=tk.NONE,
        undo=True
    )
    txt.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)

    # Button frame
    frm = tk.Frame(root)
    frm.pack(fill=tk.X, padx=8, pady=(0, 8))

    # Buttons
    btn_load = tk.Button(
        frm,
        text="Load File...",
        command=lambda: load_file_into_text(txt)
    )

    btn_save = tk.Button(
        frm,
        text="Save As...",
        command=lambda: save_text_to_file(txt)
    )

    btn_clear = tk.Button(
        frm,
        text="Clear",
        command=lambda: txt.delete("1.0", tk.END)
    )

    btn_process = tk.Button(
        frm,
        text="Process Input",
        command=lambda: process_input(txt.get("1.0", tk.END))
    )

    # FIXED: Pass the widget itself, not its contents
    btn_default = tk.Button(
        frm,
        text="Default Input",
        command=lambda: default_input(txt)
    )

    # Button layout
    btn_load.pack(side=tk.LEFT, padx=4)
    btn_save.pack(side=tk.LEFT, padx=4)
    btn_clear.pack(side=tk.LEFT, padx=4)
    btn_process.pack(side=tk.RIGHT, padx=4)
    btn_default.pack(side=tk.RIGHT, padx=4)

    root.mainloop()


if __name__ == "__main__":
    main()
