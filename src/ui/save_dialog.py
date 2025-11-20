"""
Save Dialog Module

This module provides a file save dialog for saving the processed graph
with greenery scores to a GraphML file.
"""

from tkinter import Tk, filedialog, messagebox
from typing import Callable, Optional

import networkx as nx


class SaveDialog:
    """
    Dialog for saving the processed graph to a file.
    """

    def __init__(
        self,
        graph: nx.MultiDiGraph,
        on_save_complete: Optional[Callable[[str], None]] = None,
    ):
        """
        Initialize the save dialog.

        Args:
            graph: NetworkX MultiDiGraph to save
            on_save_complete: Optional callback function called after successful save
        """
        self.graph = graph
        self.on_save_complete = on_save_complete

    def show_save_dialog(self) -> Optional[str]:
        """
        Show file save dialog and save the graph if a path is selected.

        Returns:
            Path where the file was saved, or None if cancelled
        """
        # Create a temporary window (hidden)
        temp_window = Tk()
        temp_window.withdraw()

        # Open file save dialog
        save_path = filedialog.asksaveasfilename(
            defaultextension=".graphml",
            filetypes=[("GraphML files", "*.graphml"), ("All files", "*.*")],
            title="Save Updated GraphML File",
            initialfile="updated_graph_with_greenery.graphml",
        )

        # If user cancelled, return None
        if not save_path:
            temp_window.destroy()
            return None

        # Try to save the graph
        try:
            self._save_graph(save_path)
            messagebox.showinfo(
                "Success",
                f"✓ Graph successfully saved to:\n{save_path}",
            )

            # Call callback if provided
            if self.on_save_complete:
                self.on_save_complete(save_path)

            temp_window.destroy()
            return save_path

        except Exception as e:
            messagebox.showerror(
                "Error",
                f"Failed to save graph:\n{str(e)}",
            )
            temp_window.destroy()
            return None

    def _save_graph(self, file_path: str) -> None:
        """
        Save the graph to a file using OSMnx.

        Args:
            file_path: Path where the graph should be saved

        Raises:
            Exception: If saving fails
        """
        import osmnx as ox

        print(f"Saving graph to: {file_path}")
        ox.save_graphml(self.graph, filepath=file_path)
        print("✓ Graph saved successfully")

    @staticmethod
    def show_completion_message(
        num_edges_with_greenery: int, total_edges: int, attribute_name: str
    ) -> None:
        """
        Show a message box with processing completion statistics.

        Args:
            num_edges_with_greenery: Number of edges with greenery score = 1
            total_edges: Total number of edges in the graph
            attribute_name: Name of the edge attribute containing the score
        """
        percentage = (
            (num_edges_with_greenery / total_edges * 100) if total_edges > 0 else 0
        )

        message = (
            f"✓ Processing completed successfully!\n\n"
            f"Statistics:\n"
            f"  • Total edges: {total_edges:,}\n"
            f"  • Edges with greenery: {num_edges_with_greenery:,} ({percentage:.1f}%)\n"
            f"  • Edges without greenery: {total_edges - num_edges_with_greenery:,}\n\n"
            f"Attribute: '{attribute_name}'\n\n"
            f"The updated graph is now in memory.\n"
            f"Would you like to save it to a file?"
        )

        temp_window = Tk()
        temp_window.withdraw()

        response = messagebox.askyesno("Processing Complete", message)

        temp_window.destroy()

        return response

    @staticmethod
    def show_info_message(title: str, message: str) -> None:
        """
        Show an informational message box.

        Args:
            title: Title of the message box
            message: Message content
        """
        temp_window = Tk()
        temp_window.withdraw()
        messagebox.showinfo(title, message)
        temp_window.destroy()

    @staticmethod
    def show_warning_message(title: str, message: str) -> None:
        """
        Show a warning message box.

        Args:
            title: Title of the message box
            message: Message content
        """
        temp_window = Tk()
        temp_window.withdraw()
        messagebox.showwarning(title, message)
        temp_window.destroy()

    @staticmethod
    def show_error_message(title: str, message: str) -> None:
        """
        Show an error message box.

        Args:
            title: Title of the message box
            message: Message content
        """
        temp_window = Tk()
        temp_window.withdraw()
        messagebox.showerror(title, message)
        temp_window.destroy()
