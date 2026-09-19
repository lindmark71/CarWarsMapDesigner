import tkinter as tk
from tkinter import *
from tkinter import ttk
from tkinter import messagebox

class DlgAddRamp(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.title("Add Ramp")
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

        self.label_object_x = tk.Label(self, text="Object X:", anchor="w")
        self.label_object_x.grid(row=0, column=0)

        self.var_object_x_qty = tk.DoubleVar(value=1.0)
        self.entry_object_x = ttk.Entry(self, textvariable=self.var_object_x_qty, width=5)
        self.entry_object_x.grid(row=0, column=1)

        self.label_object_y = tk.Label(self, text="Object Y:", anchor="w")
        self.label_object_y.grid(row=1, column=0)

        self.var_object_y_qty = tk.DoubleVar(value=1.0)
        self.entry_object_y = ttk.Entry(self, textvariable=self.var_object_y_qty, width=5)
        self.entry_object_y.grid(row=1, column=1)

        self.label_object_z_floor = tk.Label(self, text="Object Z Floor:", anchor="w")
        self.label_object_z_floor.grid(row=2, column=0)

        self.var_object_z_floor_qty = tk.DoubleVar(value=0.0)
        self.entry_object_z_floor = ttk.Entry(self, textvariable=self.var_object_z_floor_qty, width=5)
        self.entry_object_z_floor.grid(row=2, column=1)

        self.label_object_z_ceiling = tk.Label(self, text="Object Z Ceiling:", anchor="w")
        self.label_object_z_ceiling.grid(row=3, column=0)

        self.var_object_z_ceiling_qty = tk.DoubleVar(value=1.0)
        self.entry_object_z_ceiling = ttk.Entry(self, textvariable=self.var_object_z_ceiling_qty, width=5)
        self.entry_object_z_ceiling.grid(row=3, column=1)

        self.label_object_starting_x = tk.Label(self, text="Object Starting X:", anchor="w")
        self.label_object_starting_x.grid(row=4, column=0)

        self.var_object_starting_x_qty = tk.DoubleVar(value=0.0)
        self.entry_object_starting_x = ttk.Entry(self, textvariable=self.var_object_starting_x_qty, width=5)
        self.entry_object_starting_x.grid(row=4, column=1)

        self.label_object_starting_y = tk.Label(self, text="Object Starting Y:", anchor="w")
        self.label_object_starting_y.grid(row=5, column=0)

        self.var_object_starting_y_qty = tk.DoubleVar(value=0.0)
        self.entry_object_starting_y = ttk.Entry(self, textvariable=self.var_object_starting_y_qty, width=5)
        self.entry_object_starting_y.grid(row=5, column=1)

        self.label_orientation = tk.Label(self, text="Orientation:", anchor="w")
        self.label_orientation.grid(row=6, column=0)

        self.var_orientation = tk.DoubleVar(value=0.0)
        self.entry_orientation = ttk.Entry(self, textvariable=self.var_orientation, width=5)
        self.entry_orientation.grid(row=6, column=1)

        self.selected_color = tk.StringVar()
        self.selected_color.set("Black") # Set default option

        # Options for the dropdown
        options = ["Color"
                    , "Black"
                    , "Blue"
                    , "Light Blue"
                    , "Dark Grey"
                    , "Light Gray"
                    , "Maroon"
                    , "Orange"
                    , "Purple"
                    , "Red"
                    , "Yellow"]

        # Create the dropdown widget
        self.color_dropdown = ttk.OptionMenu(self, self.selected_color, "Color", *options)
        self.color_dropdown.grid(row=7, column=0)
        self.selected_color.trace_add("write", self.on_select_color)

        # OK button
        ok_button = ttk.Button(self, text="Ok", command=self._on_ok)
        ok_button.grid(row=8, column=0) #, padx=10, pady=20

        # Cancel button
        cancel_button = ttk.Button(self, text="Cancel", command=self._on_cancel)
        cancel_button.grid(row=8, column=1) #, padx=10, pady=20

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
