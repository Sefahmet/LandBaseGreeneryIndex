"""
Data Loader Module

This module handles loading of graph and land use data files.
It provides functionality to load GraphML files and various geospatial formats.
"""

from typing import Optional, Tuple

import geopandas as gpd
import networkx as nx
import osmnx as ox


class DataLoader:
    """
    Handles loading and initial validation of graph and land use data.
    """

    @staticmethod
    def load_graph(file_path: str) -> nx.MultiDiGraph:
        """
        Load a street network graph from a GraphML file.

        Args:
            file_path: Path to the GraphML file

        Returns:
            NetworkX MultiDiGraph representing the street network

        Raises:
            FileNotFoundError: If the file doesn't exist
            Exception: If the file cannot be loaded
        """
        try:
            print(f"Loading graph from: {file_path}")
            graph = ox.load_graphml(file_path)
            print(
                f"✓ Graph loaded successfully with {len(graph.nodes)} nodes and {len(graph.edges)} edges"
            )
            return graph
        except FileNotFoundError:
            raise FileNotFoundError(f"Graph file not found: {file_path}")
        except Exception as e:
            raise Exception(f"Failed to load GraphML file: {e}")

    @staticmethod
    def load_landuse(file_path: str) -> gpd.GeoDataFrame:
        """
        Load land use/land cover data from a geospatial file.

        Supports formats: Shapefile (.shp), GeoPackage (.gpkg), GeoJSON (.geojson)

        Args:
            file_path: Path to the land use file

        Returns:
            GeoDataFrame containing land use polygons

        Raises:
            FileNotFoundError: If the file doesn't exist
            Exception: If the file cannot be loaded
        """
        try:
            print(f"Loading land use data from: {file_path}")
            landuse_gdf = gpd.read_file(file_path)
            print(
                f"✓ Land use data loaded successfully with {len(landuse_gdf)} features"
            )
            print(f"  CRS: {landuse_gdf.crs}")
            return landuse_gdf
        except FileNotFoundError:
            raise FileNotFoundError(f"Land use file not found: {file_path}")
        except Exception as e:
            raise Exception(f"Failed to load land use file: {e}")

    @staticmethod
    def load_all(
        graph_path: str, landuse_path: str
    ) -> Tuple[nx.MultiDiGraph, gpd.GeoDataFrame]:
        """
        Load both graph and land use data files.

        Args:
            graph_path: Path to the GraphML file
            landuse_path: Path to the land use file

        Returns:
            Tuple containing (graph, landuse_gdf)

        Raises:
            Exception: If either file fails to load
        """
        graph = DataLoader.load_graph(graph_path)
        landuse_gdf = DataLoader.load_landuse(landuse_path)
        return graph, landuse_gdf

    @staticmethod
    def save_graph(graph: nx.MultiDiGraph, file_path: str) -> None:
        """
        Save a street network graph to a GraphML file.

        Args:
            graph: NetworkX MultiDiGraph to save
            file_path: Path where the file should be saved

        Raises:
            Exception: If the file cannot be saved
        """
        try:
            print(f"Saving graph to: {file_path}")
            ox.save_graphml(graph, filepath=file_path)
            print(f"✓ Graph saved successfully")
        except Exception as e:
            raise Exception(f"Failed to save graph: {e}")

    @staticmethod
    def validate_landuse_columns(landuse_gdf: gpd.GeoDataFrame) -> list:
        """
        Get list of valid column names from land use data (excluding geometry).

        Args:
            landuse_gdf: GeoDataFrame containing land use data

        Returns:
            List of column names suitable for land use classification

        Raises:
            ValueError: If no valid columns are found
        """
        column_names = list(landuse_gdf.columns)

        # Remove geometry column as it's not suitable for classification
        if "geometry" in column_names:
            column_names.remove("geometry")

        if not column_names:
            raise ValueError(
                "No valid columns found in land use data (only geometry column exists)"
            )

        return column_names

    @staticmethod
    def get_unique_values(landuse_gdf: gpd.GeoDataFrame, column_name: str) -> list:
        """
        Get sorted unique values from a specified column in land use data.

        Args:
            landuse_gdf: GeoDataFrame containing land use data
            column_name: Name of the column to extract values from

        Returns:
            Sorted list of unique values (as strings, excluding NaN)

        Raises:
            KeyError: If the column doesn't exist
        """
        try:
            unique_values = sorted(
                landuse_gdf[column_name].dropna().unique().astype(str)
            )
            return unique_values
        except KeyError:
            raise KeyError(f"Column '{column_name}' not found in land use data")
        except Exception as e:
            raise Exception(f"Failed to extract unique values: {e}")
