# LandBase Greenery Index

A modular Python application for scoring street network edges based on their proximity to green spaces using land use/land cover data.

[![Python](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub](https://img.shields.io/badge/GitHub-sefahmet-181717.svg?style=flat&logo=github)](https://github.com/sefahmet/LandBaseGreeneryIndex)

## 📋 Overview

The LandBase Greenery Index application analyzes street networks and assigns greenery scores to edges based on their spatial intersection with green space polygons (parks, forests, meadows, etc.). This tool is useful for urban planning, walkability analysis, and environmental studies.

## ✨ Features

- **Interactive GUI**: User-friendly interface for file selection and parameter configuration
- **Flexible Green Space Definition**: Select any land use values to represent green spaces
- **Spatial Analysis**: Automated spatial intersection analysis between street networks and green polygons
- **CRS Handling**: Automatic coordinate reference system alignment
- **Export Capability**: Save processed graphs with greenery scores to GraphML format
- **Modular Architecture**: Clean, maintainable codebase with separation of concerns

## 🏗️ Project Structure

```
LandBaseGreeneryIndex/
├── main.py                          # Application entry point
├── src/
│   ├── __init__.py
│   ├── app_controller.py            # Main application controller
│   ├── ui/                          # User interface modules
│   │   ├── __init__.py
│   │   ├── file_selection_window.py
│   │   ├── column_selection_window.py
│   │   ├── value_selection_window.py
│   │   └── save_dialog.py
│   └── utils/                       # Utility modules
│       ├── __init__.py
│       ├── data_loader.py           # File loading and validation
│       ├── crs_handler.py           # Coordinate system transformations
│       └── graph_processor.py       # Graph scoring logic
├── requirements.txt
└── README.md
```

## 🔧 Requirements

- Python 3.7+
- osmnx
- geopandas
- networkx
- pandas
- tkinter (usually included with Python)

## 📦 Installation

1. Clone or download this repository:
```bash
cd LandBaseGreeneryIndex
```

2. Install required packages:
```bash
pip install -r requirements.txt
```

## 🚀 Usage

### Basic Usage

Run the application with default file paths:
```bash
python main.py
```

### Custom File Paths

Specify custom paths for graph and land use files:
```bash
python main.py --graph path/to/your/graph.graphml --landuse path/to/your/landuse.shp
```

### Command Line Options

```bash
python main.py --help
```

Options:
- `-g, --graph`: Path to GraphML file (default: result.graphml)
- `-l, --landuse`: Path to land use file (default: BonnLandUse.shp)
- `-v, --version`: Show version information

## 📖 Workflow

1. **File Selection**
   - Select your GraphML street network file
   - Select your land use/land cover file (Shapefile, GeoPackage, or GeoJSON)

2. **Column Selection**
   - Choose which column in the land use data contains the land use types
   - Common column names: `fclass`, `landuse`, `type`, etc.

3. **Value Selection**
   - Select which land use values represent green spaces
   - Examples: forest, grass, park, meadow, recreation_ground
   - Use CTRL/CMD for multiple selection

4. **Processing**
   - The application performs spatial intersection analysis
   - Edges intersecting green spaces receive a score of 1
   - Other edges receive a score of 0

5. **Save Results**
   - Save the updated graph with greenery scores to a new GraphML file
   - The score is stored in the `landuse_greenery_score` edge attribute

## 📊 Data Requirements

### Street Network (GraphML)

- Format: GraphML file
- Should contain a valid street network graph
- Typically generated using OSMnx
- Must have coordinate reference system (CRS) information

Example of generating a street network:
```python
import osmnx as ox
G = ox.graph_from_place("Bonn, Germany", network_type="walk")
ox.save_graphml(G, "result.graphml")
```

### Land Use Data

- Format: Shapefile (.shp), GeoPackage (.gpkg), or GeoJSON (.geojson)
- Must contain polygon geometries
- Must have a column identifying land use types
- Should have CRS information (will be aligned automatically)

## 🔍 Example Use Cases

### Urban Walkability Analysis
Analyze pedestrian routes and identify which streets have access to green spaces.

### Environmental Planning
Quantify green space accessibility across different neighborhoods.

### Route Optimization
Weight routing algorithms to prefer streets with more greenery.

### Health Studies
Correlate health outcomes with exposure to green spaces along common routes.

## 🧪 Example Output

After processing, each edge in your graph will have a new attribute:

```python
# Load the processed graph
import osmnx as ox
G = ox.load_graphml("updated_graph_with_greenery.graphml")

# Access greenery scores
for u, v, key, data in G.edges(keys=True, data=True):
    score = data.get('landuse_greenery_score', 0)
    print(f"Edge ({u}, {v}, {key}): Greenery Score = {score}")
```

## 🎨 Module Descriptions

### `app_controller.py`
Orchestrates the entire application workflow, connecting UI components with data processing utilities.

### `data_loader.py`
Handles loading and validation of graph and land use data files. Supports multiple geospatial formats.

### `crs_handler.py`
Manages coordinate reference system transformations to ensure spatial operations work correctly.

### `graph_processor.py`
Core logic for filtering green spaces, performing spatial intersections, and assigning scores to edges.

### UI Modules
- `file_selection_window.py`: Initial file selection interface
- `column_selection_window.py`: Land use column selection
- `value_selection_window.py`: Multi-select greenery values
- `save_dialog.py`: File save functionality and message dialogs

## 🐛 Troubleshooting

### "No valid columns found in land use data"
Ensure your land use file has attribute columns besides geometry.

### "CRS mismatch warning"
The application automatically aligns CRS between datasets. This warning is informational.

### "No polygons found matching selected values"
Check that your selected values exactly match the values in your land use data (case-sensitive).

### GUI doesn't appear
Ensure tkinter is installed. On Linux: `sudo apt-get install python3-tk`

## 📝 License

This project is open source and available for educational and research purposes.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## 👥 Author

**A. Sefa Altundal**
- Email: sefaaltundal@gmail.com
- GitHub: [@sefahmet](https://github.com/sefahmet)

## 📚 References

- [OSMnx](https://github.com/gboeing/osmnx) - Python package for street networks
- [GeoPandas](https://geopandas.org/) - Geospatial data in Python
- [NetworkX](https://networkx.org/) - Network analysis in Python

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

See [CONTRIBUTING.md](CONTRIBUTING.md) for detailed guidelines.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- OpenStreetMap contributors for providing open geospatial data
- The OSMnx, GeoPandas, and NetworkX communities

## 📞 Contact

For questions, suggestions, or issues:
- Open an issue on [GitHub](https://github.com/sefahmet/LandBaseGreeneryIndex/issues)
- Email: sefaaltundal@gmail.com

## 🔄 Version History

### v1.0.0 (2024-11-21)
- Initial modular release
- Interactive GUI for all operations
- Support for multiple geospatial formats (Shapefile, GeoPackage, GeoJSON)
- Automatic CRS alignment
- Comprehensive documentation
- Command-line interface support
- Programmatic API access

## ⭐ Star History

If you find this project useful, please consider giving it a star on GitHub!

---

**Made with ❤️ for urban planning and environmental research**