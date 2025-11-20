"""
Column Selection Window Module

This module provides the UI window for selecting which column in the land use data
contains the land use type information.
"""

from tkinter import Button, Label, StringVar, Tk, ttk
from typing import Callable, List, Optional


class ColumnSelectionWindow:
    """
    Window for selecting the land use type column from available columns.
    """

    def __init__(
        self,
        column_names: List[str],
        on_column_selected: Callable[[str], None],
        default_column: Optional[str] = None,
    ):
        """
        Initialize the column selection window.

        Args:
            column_names: List of available column names
            on_column_selected: Callback function to call when column is selected
            default_column: Default column to pre-select (e.g., 'fclass')
        """
        self.column_names = column_names
        self.on_column_selected = on_column_selected
        self.window: Optional[Tk] = None
        self.column_var: Optional[StringVar] = None

        # Set default column: prefer 'fclass' if available, otherwise first column
        if default_column and default_column in column_names:
            self.default_column = default_column
        elif "fclass" in column_names:
            self.default_column = "fclass"
        elif column_names:
            self.default_column = column_names[0]
        else:
            self.default_column = None

    def create_window(self) -> Tk:
        """
        Create and configure the column selection window.

        Returns:
            Configured Tkinter window
        """
        self.window = Tk()
        self.window.title("Step 1: Land Use Column Selection")

        # Title label
        Label(
            self.window,
            text="Select the Column Containing Land Use Types:",
            font=("Arial", 12, "bold"),
        ).pack(pady=10)

        # Initialize column variable
        self.column_var = StringVar(self.window)
        if self.default_column:
            self.column_var.set(self.default_column)

        # Column dropdown menu
        column_menu = ttk.Combobox(
            self.window,
            textvariable=self.column_var,
            values=self.column_names,
            state="readonly",
            width=40,
        )
        column_menu.pack(pady=5, padx=20)

        # Help text
        Label(
            self.window,
            text="This column should contain land use classifications\n(e.g., forest, grass, park)",
            font=("Arial", 9),
            fg="gray",
        ).pack(pady=5)

        # Next button
        Button(
            self.window,
            text="NEXT (List Values)",
            command=self._on_next_clicked,
            font=("Arial", 10, "bold"),
            bg="lightblue",
        ).pack(pady=20)

        return self.window

    def _on_next_clicked(self) -> None:
        """
        Handle next button click event.
        """
        selected_column = self.column_var.get()

        if not selected_column:
            # This shouldn't happen with readonly combobox, but just in case
            return

        # Call the callback function with selected column
        self.on_column_selected(selected_column)

    def show(self) -> None:
        """
        Display the window and start the main loop.
        """
        if self.window is None:
            self.create_window()
        self.window.mainloop()

    def close(self) -> None:
        """
        Close the window.
        """
        if self.window:
            self.window.destroy()
            self.window = None
