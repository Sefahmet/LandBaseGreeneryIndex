# LandBase Greenery Index - Usage Guide

## Table of Contents
1. [Quick Start](#quick-start)
2. [Detailed Workflow](#detailed-workflow)
3. [Understanding the Output](#understanding-the-output)
4. [Advanced Usage](#advanced-usage)
5. [Troubleshooting](#troubleshooting)
6. [Tips and Best Practices](#tips-and-best-practices)

## Quick Start

### Installation

1. Navigate to the project directory:
```bash
cd LandBaseGreeneryIndex
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python main.py
```

## Detailed Workflow

### Step 1: Prepare Your Data

#### Street Network Data
You need a GraphML file containing your street network. You can generate this using OSMnx:

```python
import osmnx as ox

# Download street network for a city
G = ox.graph_from_place("Bonn, Germany", network_type="walk")

# Save to GraphML file
ox.save_graphml(G, "bonn_network.graphml")
```

#### Land Use Data
You need geospatial data with land use classifications. Supported formats:
- Shapefile (`.shp`)
- GeoPackage (`.gpkg`)
- GeoJSON (`.geojson`)

Common sources:
- OpenStreetMap land use data
- Local government GIS portals
- CORINE Land Cover (Europe)
- National Land Cover Database (USA)

### Step 2: Launch the Application

#### Method 1: Default Paths
```bash
python main.py
```
This looks for `result.graphml` and `BonnLandUse.shp` in the current directory.

#### Method 2: Custom Paths
```bash
python main.py --graph path/to/network.graphml --landuse path/to/landuse.shp
```

#### Method 3: Using the Wrapper
```bash
python greenery_scorer.py
```
(Backward compatible with old script name)

### Step 3: File Selection Window

The first window allows you to:
1. Select your GraphML file (street network)
2. Select your land use file

**Tips:**
- Use the "Browse" buttons to navigate to your files
- File paths are pre-filled with defaults
- You can manually edit the paths if needed

Click **"LOAD FILES AND START"** when ready.

### Step 4: Column Selection Window

This window shows all available columns in your land use data.

**What to look for:**
- Columns containing land use classifications
- Common names: `fclass`, `landuse`, `type`, `class`, `category`
- Avoid: `geometry`, `id`, `area_m2` (these aren't classifications)

**Default Selection:**
The app automatically selects `fclass` if available, or the first valid column.

Click **"NEXT (List Values)"** to proceed.

### Step 5: Value Selection Window

This is where you define what counts as "green space".

**How to Select:**
- Use **CTRL + Click** (Windows/Linux) or **CMD + Click** (Mac) for multiple selections
- Click and drag to select multiple items
- Selected items are highlighted

**Common Green Space Values:**

For OSM data (`fclass` column):
- `forest`
- `grass`
- `park`
- `meadow`
- `recreation_ground`
- `nature_reserve`
- `garden`
- `allotments`
- `village_green`

For CORINE data:
- `Broad-leaved forest`
- `Coniferous forest`
- `Mixed forest`
- `Natural grasslands`
- `Pastures`

**Pro Tip:** Start with obvious green spaces (forests, parks) and run the analysis. You can always run it again with different selections.

Click **"START SCORING PROCESS"** to begin analysis.

### Step 6: Processing

The application performs spatial analysis:
1. Filters land use data to selected green space types
2. Converts network edges to geometries
3. Performs spatial intersection (this can take a few minutes)
4. Assigns scores to edges

A progress message will appear. **Be patient** - processing time depends on:
- Size of your street network
- Number of land use polygons
- Computer performance

### Step 7: Review Results

After processing completes, you'll see statistics:
- Total edges in network
- Edges with greenery (score = 1)
- Edges without greenery (score = 0)
- Percentage of green edges

### Step 8: Save Results

You'll be asked if you want to save the results.

**Recommended filename:** `network_with_greenery_scores.graphml`

The saved file contains all original network data PLUS a new edge attribute: `landuse_greenery_score`

## Understanding the Output

### Edge Attribute: `landuse_greenery_score`

Each edge in your network now has this attribute:
- **Value = 1**: Edge intersects with green space
- **Value = 0**: Edge does not intersect with green space

### Using the Output in Python

```python
import osmnx as ox

# Load the scored network
G = ox.load_graphml("network_with_greenery_scores.graphml")

# Get all green edges
green_edges = [(u, v, k) for u, v, k, d in G.edges(keys=True, data=True) 
               if d.get('landuse_greenery_score', 0) == 1]

print(f"Found {len(green_edges)} edges with greenery")

# Calculate route preferring green edges
import networkx as nx

# Use inverse of greenery score as weight (prefer edges with greenery)
for u, v, k, data in G.edges(keys=True, data=True):
    score = data.get('landuse_greenery_score', 0)
    data['greenery_weight'] = 1 / (score + 0.1)  # Lower weight = preferred

# Find shortest path preferring green edges
origin = list(G.nodes())[0]
destination = list(G.nodes())[-1]
route = nx.shortest_path(G, origin, destination, weight='greenery_weight')
```

### Visualizing Results

```python
import osmnx as ox
import matplotlib.pyplot as plt

# Load network
G = ox.load_graphml("network_with_greenery_scores.graphml")

# Separate edges by score
green_edges = []
other_edges = []

for u, v, k, data in G.edges(keys=True, data=True):
    edge = (u, v, k)
    if data.get('landuse_greenery_score', 0) == 1:
        green_edges.append(edge)
    else:
        other_edges.append(edge)

# Plot
fig, ax = ox.plot_graph(G, node_size=0, edge_linewidth=0.5, 
                        edge_color='lightgray', show=False, close=False)

# Overlay green edges
ox.plot_graph(G, ax=ax, node_size=0, edge_linewidth=1.5,
              edge_color='green', show=False, close=False,
              edge_alpha=0.6, bbox=None)

plt.title(f"Green Edges: {len(green_edges)} / {len(G.edges())}")
plt.show()
```

## Advanced Usage

### Running Without GUI

If you want to process multiple cities or automate the workflow:

```python
from src.utils.data_loader import DataLoader
from src.utils.crs_handler import CRSHandler
from src.utils.graph_processor import GraphProcessor

# Load data
graph, landuse_gdf = DataLoader.load_all("network.graphml", "landuse.shp")

# Align CRS
landuse_gdf = CRSHandler.align_landuse_to_graph(landuse_gdf, graph)

# Process
processor = GraphProcessor(graph, landuse_gdf)
updated_graph = processor.process(
    landuse_column="fclass",
    greenery_values=["forest", "grass", "park", "meadow"],
    attribute_name="landuse_greenery_score"
)

# Save
DataLoader.save_graph(updated_graph, "output.graphml")
```

### Batch Processing Multiple Cities

```python
from src.app_controller import AppController
from src.utils.data_loader import DataLoader
from src.utils.crs_handler import CRSHandler
from src.utils.graph_processor import GraphProcessor

cities = {
    "Bonn": ("bonn_network.graphml", "bonn_landuse.shp"),
    "Cologne": ("cologne_network.graphml", "cologne_landuse.shp"),
    "Dusseldorf": ("dusseldorf_network.graphml", "dusseldorf_landuse.shp"),
}

greenery_values = ["forest", "grass", "park", "meadow"]

for city_name, (graph_path, landuse_path) in cities.items():
    print(f"\nProcessing {city_name}...")
    
    # Load
    graph, landuse_gdf = DataLoader.load_all(graph_path, landuse_path)
    
    # Align CRS
    landuse_gdf = CRSHandler.align_landuse_to_graph(landuse_gdf, graph)
    
    # Process
    processor = GraphProcessor(graph, landuse_gdf)
    updated_graph = processor.process(
        landuse_column="fclass",
        greenery_values=greenery_values
    )
    
    # Save
    output_path = f"{city_name.lower()}_with_greenery.graphml"
    DataLoader.save_graph(updated_graph, output_path)
    print(f"✓ Saved to {output_path}")
```

### Custom Scoring Functions

Modify `graph_processor.py` to implement custom scoring logic:

```python
def assign_greenery_scores_weighted(self, greenery_edges, weights_dict):
    """
    Assign weighted scores based on green space type.
    
    Example weights_dict:
    {
        'forest': 1.0,
        'park': 0.8,
        'grass': 0.5,
        'meadow': 0.7
    }
    """
    # Implementation here
    pass
```

## Troubleshooting

### Problem: "Failed to load GraphML file"

**Solutions:**
- Check file path is correct
- Ensure file is valid GraphML format
- Try opening file in text editor to verify it's not corrupted
- Regenerate the file using OSMnx

### Problem: "Failed to load land use file"

**Solutions:**
- Ensure all Shapefile components are present (.shp, .shx, .dbf, .prj)
- Check file is not opened in another program
- Verify file is valid geospatial format
- Try opening in QGIS to validate

### Problem: "No polygons found matching selected values"

**Causes:**
- Selected values don't exist in the data
- Column name is incorrect
- Values are case-sensitive

**Solutions:**
- Go back and check available values carefully
- Verify spelling and capitalization
- Try selecting more values

### Problem: "Processing takes too long"

**Solutions:**
- Use a smaller study area
- Simplify land use data (remove small polygons)
- Use a faster computer or cloud computing
- Consider processing overnight for large areas

### Problem: "CRS mismatch warning"

**This is usually not a problem!** The application automatically transforms coordinate systems. The warning is informational only.

### Problem: "GUI doesn't appear"

**Solutions:**
- Install tkinter: `sudo apt-get install python3-tk` (Linux)
- Try restarting your computer
- Run from command line to see error messages

## Tips and Best Practices

### 1. Start Small
Test with a small area first before processing an entire city.

### 2. Know Your Data
Open your land use file in QGIS or similar GIS software to understand what values are available.

### 3. Document Your Selections
Keep track of which greenery values you selected for reproducibility.

### 4. Validate Results
After processing, visualize a sample area to ensure results make sense.

### 5. Use Appropriate Network Types
- **Pedestrian analysis**: `network_type="walk"`
- **Cycling analysis**: `network_type="bike"`
- **Driving analysis**: `network_type="drive"`

### 6. Consider Buffer Zones
For more sophisticated analysis, you might want to modify the code to include edges within a certain distance of green spaces, not just intersecting edges.

### 7. Combine with Other Metrics
The greenery score is most valuable when combined with other metrics:
- Street width
- Tree coverage
- Building height
- Traffic volume
- Noise levels

### 8. Regular Updates
Update your data regularly as cities change:
- Land use patterns evolve
- New parks are created
- Urban development changes green spaces

## Example Workflows

### Workflow 1: Walkability Assessment

```bash
# 1. Download data
python download_data.py --city "Amsterdam" --network walk --landuse osm

# 2. Process greenery
python main.py --graph amsterdam_walk.graphml --landuse amsterdam_landuse.shp

# 3. Analyze (custom script)
python analyze_walkability.py amsterdam_with_greenery.graphml
```

### Workflow 2: Compare Cities

```bash
# Process multiple cities with same criteria
for city in bonn cologne dusseldorf; do
    python main.py --graph ${city}_network.graphml --landuse ${city}_landuse.shp
done

# Compare results
python compare_cities.py *.graphml
```

### Workflow 3: Temporal Analysis

```bash
# Compare green space access over time
python main.py --graph city_network.graphml --landuse city_landuse_2010.shp
python main.py --graph city_network.graphml --landuse city_landuse_2015.shp
python main.py --graph city_network.graphml --landuse city_landuse_2020.shp

# Analyze changes
python temporal_analysis.py city_*_2*.graphml
```

## Getting Help

If you encounter issues:

1. Check this guide
2. Review the main README.md
3. Examine error messages carefully
4. Try with example/sample data first
5. Open an issue on the project repository

## Further Reading

- OSMnx Documentation: https://osmnx.readthedocs.io/
- GeoPandas Guide: https://geopandas.org/en/stable/docs/user_guide.html
- NetworkX Tutorial: https://networkx.org/documentation/stable/tutorial.html
- OpenStreetMap Land Use: https://wiki.openstreetmap.org/wiki/Land_use

---

**Happy Scoring! 🌳**