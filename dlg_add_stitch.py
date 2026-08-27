import tkinter as tk
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from dlg_add_circle import DlgAddCircle
from dlg_add_polygon import DlgAddPolygon
from dlg_add_rectangle import DlgAddRectangle
from dlg_add_arc import DlgAddArc

class DlgAddStitch(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.title("Add Stitched Item")
        # Center the dialog on the parent window (optional)
        self.transient(parent)
        self.grab_set()  # Make it modal
        self.protocol("WM_DELETE_WINDOW", self.on_closing) # Handle window close buttons
        self.dropdown_list: list = []
        self.object_list: list = []

        # Set the dialog to be centered on the parent (optional)
        self.update_idletasks()
        x = parent.winfo_x() + (parent.winfo_width() // 2) - (self.winfo_width() // 2)
        y = parent.winfo_y() + (parent.winfo_height() // 2) - (self.winfo_height() // 2)
        self.geometry(f"+{x}+{y}")
        row: int = 0
        self.get_object_dictionaries()

        # Add widgets to the dialog (e.g., labels, entry fields, buttons)

        self.label_object_outer_radius = tk.Label(self, text="Select each type of object to be stitched together", anchor="w")
        self.label_object_outer_radius.grid(row=row, column=0)
        row += 1
        options = ["None", "Arc"]

        self.object_1 = tk.StringVar()
        # Create the dropdown widget
        self.object_dropdown = ttk.OptionMenu(self, self.object_1, "None", *options)
        self.object_dropdown.grid(row=row, column=0)
        self.object_1.trace_add("write", self.on_select_dropdown_1)
        #Build button
        self.build_button_1 = ttk.Button(self, text="Add", command=self.build_1)
        self.build_button_1.grid(row=row, column=1)

        row += 1
        # OK button
        ok_button = ttk.Button(self, text="Assemble", command=self._on_ok)
        ok_button.grid(row=row, column=0)

        # Cancel button
        cancel_button = ttk.Button(self, text="Cancel", command=self._on_cancel)
        cancel_button.grid(row=row, column=1)

    def on_select_dropdown_1(self, *args):
        self.selected_value_1 = self.object_1.get()

    def build_1(self, *args):
        self.build_item(item_number=1)

    def build_item(self, item_number):
        match(item_number):
            case 1:
                if self.selected_value_1 == "Arc":
                    self.build_arc()

    def build_circle(self):
        dialog = DlgAddCircle(self)
        result = dialog.show()
        if result: #OK was pressed, make it happen
            input_outer_radius_qty: float = dialog.var_object_outer_radius_qty.get()
            input_inner_radius_qty: float = dialog.var_object_inner_radius_qty.get()
            input_begin_degree_qty: float = dialog.var_object_begin_degree_qty.get()
            input_end_degree_qty:   float = dialog.var_object_end_degree_qty.get()
            input_z_floor_qty:      float = dialog.var_object_z_floor_qty.get()
            input_z_ceiling_qty:    float = dialog.var_object_z_ceiling_qty.get()
            input_starting_x_qty:   float = dialog.var_object_starting_x_qty.get()
            input_starting_y_qty:   float = dialog.var_object_starting_y_qty.get()
            input_color: str = dialog.selected_color.get()
            entry_dict: dict = {}
            entry_dict["Shape"] = "Circle"
            entry_dict["input_outer_radius_qty"] = input_outer_radius_qty
            entry_dict["input_inner_radius_qty"] = input_inner_radius_qty
            entry_dict["input_begin_degree_qty"] = input_begin_degree_qty
            entry_dict["input_end_degree_qty"]   = input_end_degree_qty
            entry_dict["input_z_floor_qty"]      = input_z_floor_qty
            entry_dict["input_z_ceiling_qty"]    = input_z_ceiling_qty
            entry_dict["input_starting_x_qty"]   = input_starting_x_qty
            entry_dict["input_starting_y_qty"]   = input_starting_y_qty
            entry_dict["current_speed"] = 0
            entry_dict["top_speed"]     = 0
            entry_dict["heading"]       = 0
            entry_dict["orientation"]   = 0
            entry_dict["color"]         = input_color
            self.object_list.append(entry_dict)

    def build_polygon(self):
        """Produce a dialog box to take in size and starting position for a generic polygon and add 
           the shape to the map"""
        dialog = DlgAddPolygon(self)
        result = dialog.show()
        if result: #OK was pressed, make it happen
            point_list: str = dialog.var_point_list.get()
            input_color: str = dialog.selected_color.get()
            comma_delimited_list: list = point_list.split(',')
            list_length: int = len(comma_delimited_list)
            list_of_tuples: list = []
            for loop_index in range(0, list_length, 2):
                first = comma_delimited_list[loop_index]
                second = comma_delimited_list[loop_index+1]
                list_of_tuples.append((float(first), float(second)))
            entry_dict: dict = {}
            entry_dict["Shape"]        = "Polygon"
            entry_dict["list_of_tuples"] = list_of_tuples
            entry_dict["current_speed"]  = 0
            entry_dict["top_speed"]      = 0
            entry_dict["heading"]        = 0
            entry_dict["orientation"]    = 0
            entry_dict["color"]          = input_color
            self.object_list.append(entry_dict)

    def build_rectangle(self):
        """Produce a dialog box to take in size and starting position for a rectangle/square and add 
           the shape to the map"""
        dialog = DlgAddRectangle(self)
        result = dialog.show()
        if result: #OK was pressed, make it happen
            input_x_qty: float = dialog.var_object_x_qty.get()
            input_y_qty: float = dialog.var_object_y_qty.get()
            input_z_floor_qty: float = dialog.var_object_z_floor_qty.get()
            input_z_ceiling_qty: float = dialog.var_object_z_ceiling_qty.get()
            input_starting_x_qty: float = dialog.var_object_starting_x_qty.get()
            input_starting_y_qty: float = dialog.var_object_starting_y_qty.get()
            input_color: str = dialog.selected_color.get()
            entry_dict: dict = {}
            entry_dict["Shape"] = "Rect"
            entry_dict["input_x_qty"]          = input_x_qty
            entry_dict["input_y_qty"]          = input_y_qty
            entry_dict["input_z_floor_qty"]    = input_z_floor_qty
            entry_dict["input_z_ceiling_qty"]  = input_z_ceiling_qty
            entry_dict["input_starting_x_qty"] = input_starting_x_qty
            entry_dict["input_starting_y_qty"] = input_starting_y_qty
            entry_dict["current_speed"]        = 0
            entry_dict["top_speed"]            = 0
            entry_dict["heading"]              = 0
            entry_dict["orientation"]          = 0
            entry_dict["color"]                = input_color
            self.object_list.append(entry_dict)            

    def build_arc(self):
        """Produce a dialog to allow for the creation of an arc"""
        dialog = DlgAddArc(self)
        result = dialog.show()
        if result: #OK was pressed, make it happen
            input_radius_qty:       float = dialog.var_object_radius_qty.get()
            input_begin_degree_qty: float = dialog.var_object_begin_degree_qty.get()
            input_end_degree_qty:   float = dialog.var_object_end_degree_qty.get()
            input_z_floor_qty:      float = dialog.var_object_z_floor_qty.get()
            input_z_ceiling_qty:    float = dialog.var_object_z_ceiling_qty.get()
            input_starting_x_qty:   float = dialog.var_object_starting_x_qty.get()
            input_starting_y_qty:   float = dialog.var_object_starting_y_qty.get()
            input_counter_clockwise: bool = dialog.var_object_counter_clockwise_value.get()
            input_color: str = dialog.selected_color.get()
            entry_dict: dict = {}
            entry_dict["Shape"] = "Arc"
            entry_dict["input_radius_qty"]        = input_radius_qty
            entry_dict["input_begin_degree_qty"]  = input_begin_degree_qty
            entry_dict["input_end_degree_qty"]    = input_end_degree_qty
            entry_dict["input_z_floor_qty"]       = input_z_floor_qty
            entry_dict["input_z_ceiling_qty"]     = input_z_ceiling_qty
            entry_dict["input_starting_x_qty"]    = input_starting_x_qty
            entry_dict["input_starting_y_qty"]    = input_starting_y_qty
            entry_dict["current_speed"]           = 0
            entry_dict["top_speed"]               = 0
            entry_dict["heading"]                 = 0
            entry_dict["orientation"]             = 0
            entry_dict["input_counter_clockwise"] = input_counter_clockwise
            entry_dict["color"]                   = input_color
            self.object_list.append(entry_dict)    
            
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
    
    def get_object_dictionaries(self):
        entry_dict: dict = {"Object": "None", "Class": None}
        self.dropdown_list.append(entry_dict)
        entry_dict: dict = {"Object": "Circle", "Class": DlgAddCircle}
        self.dropdown_list.append(entry_dict)
        entry_dict: dict = {"Object": "Rectangle", "Class": DlgAddRectangle}
        self.dropdown_list.append(entry_dict)
        entry_dict: dict = {"Object": "Polygon", "Class": DlgAddPolygon}
        self.dropdown_list.append(entry_dict)
        entry_dict: dict = {"Object": "Arc", "Class": DlgAddArc}
        self.dropdown_list.append(entry_dict)

if __name__ == '__main__':
    messagebox.showinfo("Debug Status", f"Don't try to debug this file directly.")
