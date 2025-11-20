"""
Main Entry Point for Greenery Scorer Application

This script serves as the main entry point for the LandBase Greenery Index application.
It initializes and starts the application controller.

Usage:
    python main.py

    Or with custom default paths:
    python main.py --graph path/to/graph.graphml --landuse path/to/landuse.shp
"""

import argparse
import sys
import warnings

# Suppress GeoPandas/Pandas warnings for cleaner output
warnings.filterwarnings("ignore", category=UserWarning)
warnings.filterwarnings("ignore", category=FutureWarning)

# Add src to path for imports
from src.app_controller import AppController


def parse_arguments():
    """
    Parse command line arguments.

    Returns:
        Parsed arguments namespace
    """
    parser = argparse.ArgumentParser(
        description="Greenery Scorer - Score street network edges based on proximity to green spaces",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py
  python main.py --graph my_network.graphml --landuse my_landuse.shp
        """,
    )

    parser.add_argument(
        "--graph",
        "-g",
        type=str,
        default="result.graphml",
        help="Path to the GraphML file (default: result.graphml)",
    )

    parser.add_argument(
        "--landuse",
        "-l",
        type=str,
        default="BonnLandUse.shp",
        help="Path to the land use file (default: BonnLandUse.shp)",
    )

    parser.add_argument(
        "--version",
        "-v",
        action="version",
        version="Greenery Scorer v1.0.0",
    )

    return parser.parse_args()


def main():
    """
    Main function to start the application.
    """
    # Parse command line arguments
    args = parse_arguments()

    try:
        # Create and start the application controller
        app = AppController(
            default_graph_path=args.graph,
            default_landuse_path=args.landuse,
        )

        # Start the application
        app.start()

    except KeyboardInterrupt:
        print("\n\nApplication interrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n\nFATAL ERROR: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
