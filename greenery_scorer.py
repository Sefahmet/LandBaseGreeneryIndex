"""
Greenery Scorer - Backward Compatibility Wrapper

This file provides backward compatibility with the old monolithic greenery_scorer.py.
It imports and runs the new modular application.

For the new modular implementation, see the 'src' directory.
For direct usage, run: python main.py

Legacy usage (still supported):
    python greenery_scorer.py
"""

import sys
import warnings

# Suppress warnings for cleaner output
warnings.filterwarnings("ignore", category=UserWarning)
warnings.filterwarnings("ignore", category=FutureWarning)

try:
    from src.app_controller import AppController

    def main():
        """
        Main entry point for backward compatibility.
        """
        print("=" * 60)
        print("GREENERY SCORER APPLICATION")
        print("Running new modular version...")
        print("=" * 60)
        print()

        # Create and start the application with default paths
        app = AppController(
            default_graph_path="result.graphml", default_landuse_path="BonnLandUse.shp"
        )

        # Start the application
        app.start()

    if __name__ == "__main__":
        try:
            main()
        except KeyboardInterrupt:
            print("\n\nApplication interrupted by user.")
            sys.exit(0)
        except Exception as e:
            print(f"\n\nERROR: {e}")
            print("\nFor the new modular version, please use: python main.py")
            sys.exit(1)

except ImportError as e:
    print("=" * 60)
    print("ERROR: Could not import modular application components")
    print("=" * 60)
    print(f"\nDetails: {e}")
    print(
        "\nPlease ensure you are in the correct directory and all dependencies are installed."
    )
    print("\nTo install dependencies:")
    print("  pip install -r requirements.txt")
    print("\nTo run the new modular version:")
    print("  python main.py")
    print("\nIf you need the old version, it has been renamed to:")
    print("  greenery_scorer_old.py")
    print("=" * 60)
    sys.exit(1)
