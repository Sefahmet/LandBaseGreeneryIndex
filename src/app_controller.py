"""
Application Controller Module

This module serves as the main controller that orchestrates the entire application flow,
connecting UI components with data processing utilities.
"""

from tkinter import messagebox
from typing import Optional

import geopandas as gpd
import networkx as nx

from .ui.column_selection_window import ColumnSelectionWindow
from .ui.file_selection_window import FileSelectionWindow
from .ui.save_dialog import SaveDialog
from .ui.value_selection_window import ValueSelectionWindow
from .utils.crs_handler import CRSHandler
from .utils.data_loader import DataLoader
from .utils.graph_processor import GraphProcessor


class AppController:
    """
    Main application controller that manages the workflow of the Greenery Scorer application.

    Workflow:
    1. File Selection - User selects graph and land use files
    2. Column Selection - User selects which column contains land use types
    3. Value Selection - User selects which values represent green spaces
    4. Processing - Graph edges are scored based on greenery intersection
    5. Save - User can save the updated graph
    """

    def __init__(
        self,
        default_graph_path: str = "result.graphml",
        default_landuse_path: str = "BonnLandUse.shp",
    ):
        """
        Initialize the application controller.

        Args:
            default_graph_path: Default path for the GraphML file
            default_landuse_path: Default path for the land use file
        """
        self.default_graph_path = default_graph_path
        self.default_landuse_path = default_landuse_path

        # Data storage
        self.graph: Optional[nx.MultiDiGraph] = None
        self.landuse_gdf: Optional[gpd.GeoDataFrame] = None
        self.selected_column: Optional[str] = None
        self.selected_values: Optional[list] = None

        # UI windows
        self.current_window = None

    def start(self) -> None:
        """
        Start the application by showing the file selection window.
        """
        print("=" * 60)
        print("GREENERY SCORER APPLICATION")
        print("=" * 60)
        print("Starting file selection...")

        file_window = FileSelectionWindow(
            on_files_selected=self._on_files_selected,
            default_graph_path=self.default_graph_path,
            default_landuse_path=self.default_landuse_path,
        )

        self.current_window = file_window
        file_window.show()

    def _on_files_selected(self, graph_path: str, landuse_path: str) -> None:
        """
        Handle file selection event.

        Args:
            graph_path: Path to the GraphML file
            landuse_path: Path to the land use file
        """
        # Validate that both paths are provided
        if not graph_path or not landuse_path:
            SaveDialog.show_error_message(
                "Error", "Please select both GraphML and Land Use file paths."
            )
            return

        # Close the file selection window
        if self.current_window:
            self.current_window.close()

        # Load the files
        try:
            self.graph, self.landuse_gdf = DataLoader.load_all(graph_path, landuse_path)
        except Exception as e:
            SaveDialog.show_error_message("Error Loading Files", str(e))
            # Restart file selection
            self.start()
            return

        # Align CRS if needed
        try:
            self.landuse_gdf = CRSHandler.align_landuse_to_graph(
                self.landuse_gdf, self.graph
            )
        except Exception as e:
            SaveDialog.show_error_message("Error Aligning CRS", str(e))
            self.start()
            return

        # Show column selection window
        self._show_column_selection()

    def _show_column_selection(self) -> None:
        """
        Show the column selection window.
        """
        try:
            # Get available columns
            column_names = DataLoader.validate_landuse_columns(self.landuse_gdf)
        except ValueError as e:
            SaveDialog.show_error_message("Error", str(e))
            return

        # Create and show column selection window
        column_window = ColumnSelectionWindow(
            column_names=column_names,
            on_column_selected=self._on_column_selected,
        )

        self.current_window = column_window
        column_window.show()

    def _on_column_selected(self, column_name: str) -> None:
        """
        Handle column selection event.

        Args:
            column_name: Name of the selected column
        """
        self.selected_column = column_name

        # Close the column selection window
        if self.current_window:
            self.current_window.close()

        # Get unique values from the selected column
        try:
            unique_values = DataLoader.get_unique_values(self.landuse_gdf, column_name)
        except Exception as e:
            SaveDialog.show_error_message(
                "Error Extracting Values",
                f"Failed to extract values from column '{column_name}':\n{str(e)}",
            )
            self._show_column_selection()
            return

        # Show value selection window
        self._show_value_selection(unique_values)

    def _show_value_selection(self, unique_values: list) -> None:
        """
        Show the value selection window.

        Args:
            unique_values: List of unique values available for selection
        """
        value_window = ValueSelectionWindow(
            column_name=self.selected_column,
            unique_values=unique_values,
            on_values_selected=self._on_values_selected,
        )

        self.current_window = value_window
        value_window.show()

    def _on_values_selected(self, selected_values: list) -> None:
        """
        Handle value selection event and start processing.

        Args:
            selected_values: List of values selected as green spaces
        """
        self.selected_values = selected_values

        # Validate that at least one value is selected
        if not selected_values:
            SaveDialog.show_warning_message(
                "Warning", "Please select at least one value as a green space."
            )
            return

        # Close the value selection window
        if self.current_window:
            self.current_window.close()

        # Show processing message
        SaveDialog.show_info_message(
            "Processing Started",
            "Spatial intersection analysis is now running.\nThis may take a while depending on dataset size.\nPlease wait...",
        )

        # Process the graph
        self._process_graph()

    def _process_graph(self) -> None:
        """
        Process the graph by assigning greenery scores to edges.
        """
        try:
            # Create graph processor
            processor = GraphProcessor(self.graph, self.landuse_gdf)

            # Process the graph
            self.graph = processor.process(
                landuse_column=self.selected_column,
                greenery_values=self.selected_values,
                attribute_name="landuse_greenery_score",
            )

            # Count edges with greenery
            num_greenery_edges = sum(
                1
                for u, v, k, data in self.graph.edges(keys=True, data=True)
                if data.get("landuse_greenery_score", 0) == 1
            )

            # Show completion message and ask if user wants to save
            should_save = SaveDialog.show_completion_message(
                num_edges_with_greenery=num_greenery_edges,
                total_edges=len(self.graph.edges),
                attribute_name="landuse_greenery_score",
            )

            if should_save:
                self._save_graph()

        except Exception as e:
            SaveDialog.show_error_message(
                "Processing Error", f"Failed to process graph:\n{str(e)}"
            )

    def _save_graph(self) -> None:
        """
        Save the processed graph to a file.
        """
        save_dialog = SaveDialog(
            graph=self.graph, on_save_complete=self._on_save_complete
        )

        save_path = save_dialog.show_save_dialog()

        if not save_path:
            print("Save cancelled by user")

    def _on_save_complete(self, save_path: str) -> None:
        """
        Handle save completion event.

        Args:
            save_path: Path where the graph was saved
        """
        print(f"Graph saved successfully to: {save_path}")
        print("\nApplication completed successfully!")
        print("=" * 60)

    def get_graph(self) -> Optional[nx.MultiDiGraph]:
        """
        Get the processed graph.

        Returns:
            Processed NetworkX MultiDiGraph with greenery scores, or None if not processed yet
        """
        return self.graph

    def get_landuse_data(self) -> Optional[gpd.GeoDataFrame]:
        """
        Get the land use GeoDataFrame.

        Returns:
            Land use GeoDataFrame, or None if not loaded yet
        """
        return self.landuse_gdf
