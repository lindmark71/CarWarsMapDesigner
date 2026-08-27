import tkinter as tk
from tkinter import *
from tkinter import ttk
from tkinter import messagebox

class DlgAddStartingPosition(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.result: bool = True
        self.parent = parent
        self.title("Add Starting Position")
        self.output_color: str = "Color"
        # Center the dialog on the parent window (optional)
        self.transient(parent)
        self.grab_set()  # Make it modal
        self.protocol("WM_DELETE_WINDOW", self.on_closing) # Handle window close buttons

        # Set the dialog to be centered on the parent (optional)
        self.update_idletasks()
        x = parent.winfo_x() + (parent.winfo_width() // 2) - (self.winfo_width() // 2)
        y = parent.winfo_y() + (parent.winfo_height() // 2) - (self.winfo_height() // 2)
        self.geometry(f"+{x}+{y}")

        # Add widgets to the dialog (e.g., labels, entry fields, buttons)

        self.label_position_number = tk.Label(self, text="Starting Position #:", anchor="w")
        self.label_position_number.grid(row=0, column=0)

        self.var_position_number = tk.StringVar(value="")
        self.entry_position_number = ttk.Entry(self, textvariable=self.var_position_number, width=5)
        self.entry_position_number.grid(row=0, column=1)

        self.label_object_x = tk.Label(self, text="Starting Position X:", anchor="w")
        self.label_object_x.grid(row=1, column=0)

        self.var_object_x_qty = tk.DoubleVar(value=1.0)
        self.entry_object_x = ttk.Entry(self, textvariable=self.var_object_x_qty, width=5)
        self.entry_object_x.grid(row=1, column=1)

        self.label_object_y = tk.Label(self, text="Starting Position Y:", anchor="w")
        self.label_object_y.grid(row=2, column=0)

        self.var_object_y_qty = tk.DoubleVar(value=1.0)
        self.entry_object_y = ttk.Entry(self, textvariable=self.var_object_y_qty, width=5)
        self.entry_object_y.grid(row=2, column=1)

        self.label_orientation = tk.Label(self, text="Orientation:", anchor="w")
        self.label_orientation.grid(row=3, column=0)

        self.var_orientation = tk.DoubleVar(value=0.0)
        self.entry_orientation = ttk.Entry(self, textvariable=self.var_orientation, width=5)
        self.entry_orientation.grid(row=3, column=1)

        self.selected_color = tk.StringVar()
        self.selected_color.set("Blue") # Set default option

        # Options for the dropdown
        options = ["Color"
                    , "Blue"
                    , "Light Blue"
                    , "Brown"
                    , "Light Gray"
                    , "Maroon"
                    , "Orange"
                    , "Purple"
                    , "Red"
                    , "Yellow"]

        # Create the dropdown widget
        self.color_dropdown = ttk.OptionMenu(self, self.selected_color, "Color", *options)
        self.color_dropdown.grid(row=6, column=0)
        self.selected_color.trace_add("write", self.on_select_color)

        # OK button
        ok_button = ttk.Button(self, text="Ok", command=self._on_ok)
        ok_button.grid(row=7, column=0) #, padx=10, pady=20

        # Cancel button
        cancel_button = ttk.Button(self, text="Cancel", command=self._on_cancel)
        cancel_button.grid(row=7, column=1) #, padx=10, pady=20

    def on_select_color(self, *args):
       """Gather the selected value from the dropdown and store it in the member variable"""
       self.output_color = self.selected_color.get()

    def on_closing(self):
        # You can add custom logic here before closing
        self.destroy()

    def _on_ok(self):
        self.result = True
        self.destroy()

    def _on_cancel(self):
        self.result = False
        self.destroy()

    def show(self):
        self.parent.wait_window(self) # Wait until the dialog is destroyed
        return self.result

if __name__ == '__main__':
    messagebox.showinfo("Debug Status", f"Don't try to debug this file directly.")
