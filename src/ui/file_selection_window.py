"""
File Selection Window Module

This module provides the initial UI window for selecting input files
(GraphML and land use data files).
"""

from tkinter import Button, Entry, Label, StringVar, Tk, filedialog
from typing import Callable, Optional


class FileSelectionWindow:
    """
    Initial window for selecting graph and land use data files.
    """

    def __init__(
        self,
        on_files_selected: Callable[[str, str], None],
        default_graph_path: str = "result.graphml",
        default_landuse_path: str = "BonnLandUse.shp",
    ):
        """
        Initialize the file selection window.

        Args:
            on_files_selected: Callback function to call when files are selected
            default_graph_path: Default path for the GraphML file
            default_landuse_path: Default path for the land use file
        """
        self.on_files_selected = on_files_selected
        self.window: Optional[Tk] = None
        self.graph_path_var: Optional[StringVar] = None
        self.landuse_path_var: Optional[StringVar] = None
        self.default_graph_path = default_graph_path
        self.default_landuse_path = default_landuse_path

    def create_window(self) -> Tk:
        """
        Create and configure the file selection window.

        Returns:
            Configured Tkinter window
        """
        self.window = Tk()
        self.window.title("File Selection - Greenery Scorer")

        # Initialize path variables
        self.graph_path_var = StringVar(self.window, value=self.default_graph_path)
        self.landuse_path_var = StringVar(self.window, value=self.default_landuse_path)

        # GraphML file section
        Label(
            self.window,
            text="1. GraphML File Path (*.graphml):",
            font=("Arial", 10),
        ).pack(pady=5)

        Entry(self.window, textvariable=self.graph_path_var, width=50).pack(padx=20)

        Button(
            self.window,
            text="Browse (Graph)",
            command=self._browse_graph_file,
        ).pack()

        # Land use file section
        Label(
            self.window,
            text="2. Land Use/Cover File Path (*.shp, *.gpkg, *.geojson):",
            font=("Arial", 10),
        ).pack(pady=5)

        Entry(self.window, textvariable=self.landuse_path_var, width=50).pack(padx=20)

        Button(
            self.window,
            text="Browse (Land Use)",
            command=self._browse_landuse_file,
        ).pack()

        # Start button
        Button(
            self.window,
            text="LOAD FILES AND START",
            command=self._on_start_clicked,
            font=("Arial", 12, "bold"),
            bg="yellow",
        ).pack(pady=20)

        return self.window

    def _browse_graph_file(self) -> None:
        """
        Open file browser dialog for selecting GraphML file.
        """
        file_path = filedialog.askopenfilename(
            defaultextension=".graphml",
            initialfile=self.default_graph_path,
            filetypes=[("GraphML files", "*.graphml"), ("All files", "*.*")],
            title="Select GraphML File",
        )

        if file_path:
            self.graph_path_var.set(file_path)

    def _browse_landuse_file(self) -> None:
        """
        Open file browser dialog for selecting land use file.
        """
        file_path = filedialog.askopenfilename(
            initialfile=self.default_landuse_path,
            filetypes=[
                ("Shapefile", "*.shp"),
                ("GeoPackage", "*.gpkg"),
                ("GeoJSON", "*.geojson"),
                ("All files", "*.*"),
            ],
            title="Select Land Use File",
        )

        if file_path:
            self.landuse_path_var.set(file_path)

    def _on_start_clicked(self) -> None:
        """
        Handle start button click event.
        """
        graph_path = self.graph_path_var.get()
        landuse_path = self.landuse_path_var.get()

        # Call the callback function with selected paths
        self.on_files_selected(graph_path, landuse_path)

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
