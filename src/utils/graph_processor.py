"""
Graph Processor Module

This module handles the core logic of scoring street network edges
based on their intersection with green space polygons.
"""

from typing import List, Tuple

import geopandas as gpd
import networkx as nx
import osmnx as ox


class GraphProcessor:
    """
    Processes street network graphs and assigns greenery scores to edges.
    """

    def __init__(self, graph: nx.MultiDiGraph, landuse_gdf: gpd.GeoDataFrame):
        """
        Initialize the GraphProcessor.

        Args:
            graph: NetworkX MultiDiGraph representing the street network
            landuse_gdf: GeoDataFrame containing land use polygons
        """
        self.graph = graph
        self.landuse_gdf = landuse_gdf

    def filter_green_polygons(
        self, landuse_column: str, greenery_values: List[str]
    ) -> gpd.GeoDataFrame:
        """
        Filter land use data to include only green space polygons.

        Args:
            landuse_column: Name of the column containing land use types
            greenery_values: List of values that represent green spaces

        Returns:
            GeoDataFrame containing only green space polygons

        Raises:
            ValueError: If no polygons match the greenery values
        """
        print(f"\nFiltering green spaces from column: '{landuse_column}'")
        print(f"Green space values: {greenery_values}")

        green_polygons = self.landuse_gdf[
            self.landuse_gdf[landuse_column].isin(greenery_values)
        ].copy()

        if green_polygons.empty:
            raise ValueError(
                f"No polygons found matching the selected greenery values: {greenery_values}"
            )

        print(f"✓ Found {len(green_polygons)} green space polygons")
        return green_polygons

    def convert_edges_to_geodataframe(self) -> gpd.GeoDataFrame:
        """
        Convert graph edges to a GeoDataFrame with geometries.

        Returns:
            GeoDataFrame containing edge geometries and attributes

        Raises:
            Exception: If conversion fails
        """
        try:
            print("Converting graph edges to GeoDataFrame...")
            # fill_edge_geometry=True ensures LineString geometries are created
            # When nodes=False, only edges GeoDataFrame is returned (not a tuple)
            gdf_edges = ox.graph_to_gdfs(
                self.graph, nodes=False, edges=True, fill_edge_geometry=True
            )

            # Reset index to make 'u', 'v', 'key' accessible as columns
            gdf_edges_reset = gdf_edges.reset_index()

            print(f"✓ Converted {len(gdf_edges_reset)} edges to GeoDataFrame")
            return gdf_edges_reset

        except Exception as e:
            raise Exception(f"Failed to convert edges to GeoDataFrame: {e}")

    def find_edges_intersecting_green_spaces(
        self, gdf_edges: gpd.GeoDataFrame, green_polygons: gpd.GeoDataFrame
    ) -> List[Tuple[int, int, int]]:
        """
        Find edges that intersect with green space polygons.

        Args:
            gdf_edges: GeoDataFrame containing street network edges
            green_polygons: GeoDataFrame containing green space polygons

        Returns:
            List of (u, v, key) tuples representing edges that intersect green spaces
        """
        print("\nPerforming spatial intersection analysis...")
        print("This may take a while depending on dataset size...")

        # Perform spatial join to find intersections
        # We only need u, v, key, and geometry columns
        edges_with_greenery = gpd.sjoin(
            gdf_edges[["u", "v", "key", "geometry"]],
            green_polygons[["geometry"]],
            how="inner",
            predicate="intersects",
        )

        # Get unique edges (remove duplicates from multiple polygon intersections)
        greenery_edges_uvk = list(
            edges_with_greenery[["u", "v", "key"]]
            .drop_duplicates()
            .itertuples(index=False, name=None)
        )

        print(f"✓ Found {len(greenery_edges_uvk)} edges intersecting green spaces")
        return greenery_edges_uvk

    def assign_greenery_scores(
        self,
        greenery_edges: List[Tuple[int, int, int]],
        attribute_name: str = "landuse_greenery_score",
    ) -> nx.MultiDiGraph:
        """
        Assign greenery scores to graph edges.

        Edges intersecting green spaces receive a score of 1,
        all other edges receive a score of 0.

        Args:
            greenery_edges: List of (u, v, key) tuples for edges with greenery
            attribute_name: Name of the edge attribute to store the score

        Returns:
            Updated graph with greenery scores assigned
        """
        print(f"\nAssigning greenery scores to edges...")

        # Initialize all edges with score 0
        nx.set_edge_attributes(self.graph, 0, name=attribute_name)

        # Assign score 1 to edges intersecting green spaces
        greenery_scores = {(u, v, k): 1 for u, v, k in greenery_edges}
        nx.set_edge_attributes(self.graph, greenery_scores, name=attribute_name)

        print(f"✓ Assigned score 1 to {len(greenery_edges)} edges")
        print(
            f"✓ Assigned score 0 to {len(self.graph.edges) - len(greenery_edges)} edges"
        )

        return self.graph

    def process(
        self,
        landuse_column: str,
        greenery_values: List[str],
        attribute_name: str = "landuse_greenery_score",
    ) -> nx.MultiDiGraph:
        """
        Complete processing pipeline: filter green spaces, find intersections,
        and assign scores.

        Args:
            landuse_column: Name of the column containing land use types
            greenery_values: List of values that represent green spaces
            attribute_name: Name of the edge attribute to store the score

        Returns:
            Updated graph with greenery scores assigned

        Raises:
            ValueError: If greenery_values is empty
            Exception: If processing fails
        """
        if not greenery_values:
            raise ValueError("No greenery values selected. Please select at least one.")

        try:
            # Step 1: Filter green space polygons
            green_polygons = self.filter_green_polygons(landuse_column, greenery_values)

            # Step 2: Convert edges to GeoDataFrame
            gdf_edges = self.convert_edges_to_geodataframe()

            # Step 3: Find edges intersecting green spaces
            greenery_edges = self.find_edges_intersecting_green_spaces(
                gdf_edges, green_polygons
            )

            # Step 4: Assign scores to edges
            updated_graph = self.assign_greenery_scores(greenery_edges, attribute_name)

            print("\n" + "=" * 60)
            print("✓ PROCESSING COMPLETED SUCCESSFULLY")
            print("=" * 60)
            print(f"Total edges: {len(self.graph.edges)}")
            print(f"Edges with greenery (score=1): {len(greenery_edges)}")
            print(
                f"Edges without greenery (score=0): {len(self.graph.edges) - len(greenery_edges)}"
            )
            print(f"Attribute name: '{attribute_name}'")
            print("=" * 60)

            return updated_graph

        except Exception as e:
            raise Exception(f"Processing failed: {e}")

    @staticmethod
    def validate_crs_match(
        gdf_edges: gpd.GeoDataFrame, green_polygons: gpd.GeoDataFrame
    ) -> bool:
        """
        Validate that edges and green polygons have matching CRS.

        Args:
            gdf_edges: GeoDataFrame containing edges
            green_polygons: GeoDataFrame containing green space polygons

        Returns:
            True if CRS match, False otherwise
        """
        if gdf_edges.crs != green_polygons.crs:
            print(
                f"⚠ CRS mismatch: Edges ({gdf_edges.crs}) vs Green Polygons ({green_polygons.crs})"
            )
            return False
        return True
