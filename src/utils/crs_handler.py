"""
CRS Handler Module

This module handles Coordinate Reference System (CRS) transformations
between graph and land use data to ensure spatial operations work correctly.
"""

from typing import Optional

import geopandas as gpd
import networkx as nx


class CRSHandler:
    """
    Handles CRS validation and transformation operations.
    """

    @staticmethod
    def get_graph_crs(graph: nx.MultiDiGraph) -> Optional[str]:
        """
        Extract the CRS from a NetworkX graph.

        Args:
            graph: NetworkX MultiDiGraph with CRS information

        Returns:
            CRS string if available, None otherwise
        """
        return graph.graph.get("crs", None)

    @staticmethod
    def align_landuse_to_graph(
        landuse_gdf: gpd.GeoDataFrame, graph: nx.MultiDiGraph
    ) -> gpd.GeoDataFrame:
        """
        Transform land use GeoDataFrame to match the graph's CRS.

        If the graph has no CRS defined, the land use CRS is preserved.
        If CRS are already matching, no transformation is performed.

        Args:
            landuse_gdf: GeoDataFrame containing land use data
            graph: NetworkX MultiDiGraph representing the street network

        Returns:
            GeoDataFrame with CRS matching the graph
        """
        target_crs = CRSHandler.get_graph_crs(graph)

        # If graph has no CRS, keep original landuse CRS
        if target_crs is None:
            print("⚠ Warning: Graph has no CRS defined. Using land use CRS.")
            return landuse_gdf.copy()

        # If CRS already match, no transformation needed
        if landuse_gdf.crs == target_crs:
            print(f"✓ CRS already aligned: {landuse_gdf.crs}")
            return landuse_gdf.copy()

        # Transform land use CRS to match graph CRS
        print(f"Transforming land use CRS: {landuse_gdf.crs} -> {target_crs}")
        landuse_transformed = landuse_gdf.to_crs(target_crs)
        print("✓ CRS transformation completed")

        return landuse_transformed

    @staticmethod
    def validate_crs_compatibility(
        landuse_gdf: gpd.GeoDataFrame, graph: nx.MultiDiGraph
    ) -> bool:
        """
        Check if land use and graph CRS are compatible.

        Args:
            landuse_gdf: GeoDataFrame containing land use data
            graph: NetworkX MultiDiGraph representing the street network

        Returns:
            True if CRS are compatible or can be transformed, False otherwise
        """
        if landuse_gdf.crs is None:
            print("⚠ Warning: Land use data has no CRS defined")
            return False

        graph_crs = CRSHandler.get_graph_crs(graph)
        if graph_crs is None:
            print("⚠ Warning: Graph has no CRS defined")
            return True  # Can still proceed with land use CRS

        return True

    @staticmethod
    def get_crs_info(graph: nx.MultiDiGraph, landuse_gdf: gpd.GeoDataFrame) -> dict:
        """
        Get CRS information for both graph and land use data.

        Args:
            graph: NetworkX MultiDiGraph representing the street network
            landuse_gdf: GeoDataFrame containing land use data

        Returns:
            Dictionary containing CRS information for both datasets
        """
        return {
            "graph_crs": CRSHandler.get_graph_crs(graph),
            "landuse_crs": str(landuse_gdf.crs) if landuse_gdf.crs else None,
            "crs_match": str(landuse_gdf.crs) == str(CRSHandler.get_graph_crs(graph)),
        }
