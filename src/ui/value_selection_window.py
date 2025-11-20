"""
Value Selection Window Module

This module provides the UI window for selecting which land use values
should be considered as green spaces (multi-select capability).
"""

from tkinter import (
    BOTH,
    END,
    LEFT,
    MULTIPLE,
    RIGHT,
    Button,
    Frame,
    Label,
    Listbox,
    Scrollbar,
    StringVar,
    Tk,
    Y,
)
from typing import Callable, List, Optional


class ValueSelectionWindow:
    """
    Window for selecting multiple land use values that represent green spaces.
    """

    def __init__(
        self,
        column_name: str,
        unique_values: List[str],
        on_values_selected: Callable[[List[str]], None],
    ):
        """
        Initialize the value selection window.

        Args:
            column_name: Name of the land use column being processed
            unique_values: List of unique values available for selection
            on_values_selected: Callback function to call when values are selected
        """
        self.column_name = column_name
        self.unique_values = unique_values
        self.on_values_selected = on_values_selected
        self.window: Optional[Tk] = None
        self.value_listbox: Optional[Listbox] = None

    def create_window(self) -> Tk:
        """
        Create and configure the value selection window.

        Returns:
            Configured Tkinter window
        """
        self.window = Tk()
        self.window.title("Step 2: Select Green Space Values")

        # Column name label
        Label(
            self.window,
            text=f"Column: **{self.column_name}**",
            font=("Arial", 10, "bold"),
        ).pack(pady=5)

        # Instructions label
        Label(
            self.window,
            text="Select Values to Consider as Green Spaces (CTRL for Multiple Selection):",
            font=("Arial", 12),
        ).pack(pady=5)

        # Help text
        Label(
            self.window,
            text="Examples: forest, grass, park, meadow, recreation_ground, etc.",
            font=("Arial", 9),
            fg="gray",
        ).pack(pady=2)

        # Listbox frame with scrollbar
        listbox_frame = Frame(self.window)
        listbox_frame.pack(padx=20, pady=10)

        # Scrollbar
        scrollbar = Scrollbar(listbox_frame)
        scrollbar.pack(side=RIGHT, fill=Y)

        # Listbox with multiple selection mode
        self.value_listbox = Listbox(
            listbox_frame,
            selectmode=MULTIPLE,
            yscrollcommand=scrollbar.set,
            width=50,
            height=15,
        )

        # Populate listbox with values
        for value in self.unique_values:
            self.value_listbox.insert(END, value)

        self.value_listbox.pack(side=LEFT, fill=BOTH)
        scrollbar.config(command=self.value_listbox.yview)

        # Info label
        Label(
            self.window,
            text=f"Total available values: {len(self.unique_values)}",
            font=("Arial", 9),
            fg="blue",
        ).pack(pady=5)

        # Start scoring button
        Button(
            self.window,
            text="START SCORING PROCESS",
            command=self._on_start_scoring_clicked,
            font=("Arial", 10, "bold"),
            bg="lightgreen",
        ).pack(pady=20)

        return self.window

    def _on_start_scoring_clicked(self) -> None:
        """
        Handle start scoring button click event.
        Retrieves selected values and calls the callback function.
        """
        # Get selected indices
        selected_indices = self.value_listbox.curselection()

        # Convert indices to actual values
        selected_values = [self.value_listbox.get(i) for i in selected_indices]

        # Call the callback function with selected values
        self.on_values_selected(selected_values)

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

    def get_selected_values(self) -> List[str]:
        """
        Get currently selected values from the listbox.

        Returns:
            List of selected values
        """
        if not self.value_listbox:
            return []

        selected_indices = self.value_listbox.curselection()
        return [self.value_listbox.get(i) for i in selected_indices]
