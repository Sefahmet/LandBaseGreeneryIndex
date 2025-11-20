# Project Structure Documentation

## Overview

This document provides a comprehensive overview of the LandBase Greenery Index project structure, explaining the purpose and relationships of each component.

## Directory Layout

```
LandBaseGreeneryIndex/
├── main.py                          # Application entry point
├── greenery_scorer.py               # Backward compatibility wrapper
├── greenery_scorer_old.py           # Original monolithic implementation (backup)
├── requirements.txt                 # Python package dependencies
├── README.md                        # Project overview and quick start
├── USAGE_GUIDE.md                   # Detailed usage instructions
├── PROJECT_STRUCTURE.md            # This file
├── .gitignore                       # Git ignore patterns
│
├── src/                             # Main source code directory
│   ├── __init__.py                  # Package initialization
│   ├── app_controller.py            # Main application controller
│   │
│   ├── ui/                          # User interface modules
│   │   ├── __init__.py
│   │   ├── file_selection_window.py
│   │   ├── column_selection_window.py
│   │   ├── value_selection_window.py
│   │   └── save_dialog.py
│   │
│   └── utils/                       # Utility modules
│       ├── __init__.py
│       ├── data_loader.py
│       ├── crs_handler.py
│       └── graph_processor.py
│
└── [Data Files]                     # User's data files (gitignored)
    ├── *.graphml                    # Street network graphs
    ├── *.shp, *.shx, *.dbf, *.prj  # Land use shapefiles
    ├── *.gpkg                       # GeoPackage files
    └── *.geojson                    # GeoJSON files
```

## Core Components

### Entry Points

#### `main.py`
**Purpose:** Primary entry point for the application.

**Key Features:**
- Command-line argument parsing
- Application initialization
- Error handling and graceful shutdown
- Supports custom file paths via CLI arguments

**Usage:**
```bash
python main.py [--graph PATH] [--landuse PATH]
```

#### `greenery_scorer.py`
**Purpose:** Backward compatibility wrapper for users familiar with the old script name.

**Key Features:**
- Maintains compatibility with legacy usage
- Redirects to new modular implementation
- Provides helpful error messages if imports fail

**Usage:**
```bash
python greenery_scorer.py
```

### Application Controller

#### `src/app_controller.py`
**Purpose:** Orchestrates the entire application workflow.

**Responsibilities:**
- Manages application state (graph, landuse data, selections)
- Coordinates UI window transitions
- Handles user interactions and callbacks
- Invokes data processing utilities
- Error handling and user feedback

**Key Classes:**
- `AppController`: Main controller class

**Workflow:**
1. File Selection → Column Selection → Value Selection → Processing → Save

### UI Modules (`src/ui/`)

All UI modules follow a consistent pattern:
- Window creation and configuration
- Event handling
- Callback-based communication
- Window lifecycle management (show/close)

#### `file_selection_window.py`
**Purpose:** Initial window for selecting input files.

**Features:**
- GraphML file browser
- Land use file browser
- Default path suggestions
- Path validation

**Key Classes:**
- `FileSelectionWindow`: File selection interface

#### `column_selection_window.py`
**Purpose:** Window for selecting the land use type column.

**Features:**
- Dropdown menu with all available columns
- Smart default selection (prefers 'fclass')
- Column validation
- Helpful descriptions

**Key Classes:**
- `ColumnSelectionWindow`: Column selection interface

#### `value_selection_window.py`
**Purpose:** Window for multi-selecting green space values.

**Features:**
- Multi-select listbox (CTRL/CMD + click)
- Scrollable list for many values
- Value count display
- Selection validation

**Key Classes:**
- `ValueSelectionWindow`: Value selection interface

#### `save_dialog.py`
**Purpose:** Handles file saving and user notifications.

**Features:**
- File save dialog
- Success/error/warning message boxes
- Processing completion statistics
- Reusable message box utilities

**Key Classes:**
- `SaveDialog`: File save functionality

**Static Methods:**
- `show_completion_message()`: Display processing results
- `show_info_message()`: Informational messages
- `show_warning_message()`: Warning messages
- `show_error_message()`: Error messages

### Utility Modules (`src/utils/`)

#### `data_loader.py`
**Purpose:** Handles all file I/O operations for graph and land use data.

**Key Classes:**
- `DataLoader`: Static methods for data loading and saving

**Key Methods:**
- `load_graph()`: Load GraphML files
- `load_landuse()`: Load geospatial land use files
- `load_all()`: Load both graph and land use data
- `save_graph()`: Save processed graphs
- `validate_landuse_columns()`: Get valid column names
- `get_unique_values()`: Extract unique values from a column

**Supported Formats:**
- GraphML (`.graphml`) for street networks
- Shapefile (`.shp`) for land use
- GeoPackage (`.gpkg`) for land use
- GeoJSON (`.geojson`) for land use

#### `crs_handler.py`
**Purpose:** Manages coordinate reference system transformations.

**Key Classes:**
- `CRSHandler`: Static methods for CRS operations

**Key Methods:**
- `get_graph_crs()`: Extract CRS from graph
- `align_landuse_to_graph()`: Transform land use CRS to match graph
- `validate_crs_compatibility()`: Check CRS compatibility
- `get_crs_info()`: Get CRS information for both datasets

**Why It's Important:**
Spatial operations require matching coordinate systems. This module ensures proper alignment before intersection analysis.

#### `graph_processor.py`
**Purpose:** Core logic for scoring edges based on greenery intersection.

**Key Classes:**
- `GraphProcessor`: Processes graphs and assigns greenery scores

**Key Methods:**
- `filter_green_polygons()`: Filter land use data to green spaces
- `convert_edges_to_geodataframe()`: Convert graph edges to GeoDataFrame
- `find_edges_intersecting_green_spaces()`: Spatial intersection analysis
- `assign_greenery_scores()`: Assign scores to edges
- `process()`: Complete processing pipeline

**Processing Pipeline:**
1. Filter land use data → green space polygons
2. Convert graph edges → GeoDataFrame with geometries
3. Spatial join → find intersecting edges
4. Score assignment → 1 for greenery, 0 for no greenery

## Data Flow

```
User Input (Files)
      ↓
FileSelectionWindow
      ↓
DataLoader.load_all()
      ↓
CRSHandler.align_landuse_to_graph()
      ↓
ColumnSelectionWindow
      ↓
DataLoader.get_unique_values()
      ↓
ValueSelectionWindow
      ↓
GraphProcessor.process()
      ├─ filter_green_polygons()
      ├─ convert_edges_to_geodataframe()
      ├─ find_edges_intersecting_green_spaces()
      └─ assign_greenery_scores()
      ↓
Updated Graph (in memory)
      ↓
SaveDialog
      ↓
DataLoader.save_graph()
      ↓
Output File (GraphML)
```

## Design Patterns

### Separation of Concerns
- **UI Layer** (`src/ui/`): Handles user interaction
- **Business Logic** (`src/utils/`): Processes data
- **Controller** (`src/app_controller.py`): Coordinates components

### Callback Pattern
Windows communicate via callback functions:
```python
window = FileSelectionWindow(on_files_selected=callback_function)
```

### Static Utility Classes
Utility classes use static methods for stateless operations:
```python
graph = DataLoader.load_graph("path.graphml")
```

### Single Responsibility
Each module has one clear purpose:
- `data_loader.py` → File I/O only
- `crs_handler.py` → CRS operations only
- `graph_processor.py` → Graph processing only

## Dependencies

### External Libraries
- **osmnx**: Street network data and GraphML handling
- **geopandas**: Geospatial data operations
- **networkx**: Graph data structures and algorithms
- **pandas**: Data manipulation
- **shapely**: Geometric operations
- **tkinter**: GUI framework (included with Python)

### Internal Dependencies
```
app_controller.py
    ├─ imports all UI modules
    └─ imports all utility modules

UI modules
    └─ minimal dependencies (only tkinter)

Utility modules
    └─ minimal cross-dependencies
```

## Extension Points

### Adding New UI Windows
1. Create new file in `src/ui/`
2. Follow existing window pattern
3. Implement `create_window()`, `show()`, `close()`
4. Add to `src/ui/__init__.py`
5. Integrate into `app_controller.py`

### Adding New Data Formats
1. Extend `DataLoader` class
2. Add new `load_X()` method
3. Update file dialog filters in UI
4. Test with sample data

### Custom Scoring Algorithms
1. Extend `GraphProcessor` class
2. Add new scoring method
3. Parameterize in `app_controller.py`
4. Update UI if needed

### Adding Analysis Tools
1. Create new module in `src/utils/`
2. Import in scripts or notebooks
3. Use processed graph as input

## Testing Strategy

### Manual Testing Checklist
- [ ] File selection with various formats
- [ ] Column selection with different datasets
- [ ] Value selection with many/few values
- [ ] Processing with small/large datasets
- [ ] Save functionality
- [ ] Error handling (invalid files, missing data)
- [ ] CRS transformation with different systems

### Automated Testing (Future)
```
tests/
├── test_data_loader.py
├── test_crs_handler.py
├── test_graph_processor.py
└── test_integration.py
```

## Configuration

### Default Paths
Set in `main.py` and `app_controller.py`:
```python
default_graph_path = "result.graphml"
default_landuse_path = "BonnLandUse.shp"
```

### Edge Attribute Name
Defined in `graph_processor.py`:
```python
attribute_name = "landuse_greenery_score"
```

### CRS Settings
Automatic alignment, configurable in `crs_handler.py` if needed.

## Best Practices

### Code Style
- Follow PEP 8 guidelines
- Use type hints where appropriate
- Write descriptive docstrings
- Use meaningful variable names

### Error Handling
- Use try-except blocks appropriately
- Provide helpful error messages to users
- Log errors for debugging
- Fail gracefully with user feedback

### Documentation
- Keep README.md updated
- Document public APIs with docstrings
- Provide usage examples
- Maintain this structure document

### Version Control
- Use `.gitignore` to exclude data files
- Commit logical, atomic changes
- Write descriptive commit messages
- Tag releases

## Migration from Old Version

### Changes from `greenery_scorer_old.py`
1. **Monolithic → Modular**: Single file split into logical modules
2. **Global Variables → Class State**: Better encapsulation
3. **Mixed Concerns → Separation**: UI, logic, and data handling separated
4. **Hard-coded → Configurable**: More flexible and reusable
5. **English → English**: All comments and variables in English

### Backward Compatibility
The `greenery_scorer.py` wrapper ensures old usage patterns still work:
```bash
python greenery_scorer.py  # Still works!
```

## Future Enhancements

### Potential Features
- [ ] Weighted scoring based on green space type
- [ ] Buffer distance analysis (not just intersection)
- [ ] Batch processing multiple cities
- [ ] Configuration file support
- [ ] Progress bars for long operations
- [ ] Visualization of results in GUI
- [ ] Export to additional formats (CSV, GeoJSON)
- [ ] Web interface version
- [ ] API for integration with other tools

### Performance Optimizations
- [ ] Spatial indexing for faster intersections
- [ ] Parallel processing for large datasets
- [ ] Caching intermediate results
- [ ] Memory-efficient streaming for huge files

## Troubleshooting

### Common Issues
1. **Import Errors**: Ensure all dependencies installed
2. **Path Issues**: Use absolute paths or run from project root
3. **CRS Warnings**: Usually harmless, automatic alignment works
4. **Memory Issues**: Process smaller areas or use more RAM

### Debug Mode
Enable detailed logging by modifying `main.py`:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## Maintenance

### Regular Tasks
- Update dependencies: `pip install -U -r requirements.txt`
- Test with new OSMnx versions
- Review and update documentation
- Check for security updates

### When to Refactor
- Code duplication across modules
- Functions growing too large (>50 lines)
- Tight coupling between modules
- User feedback indicating confusion

## Contact and Support

For questions, issues, or contributions:
- Review documentation first
- Check existing issues
- Provide minimal reproducible example
- Include error messages and logs

---

**Document Version:** 1.0.0  
**Last Updated:** November 2024  
**Author:** A. Sefa Altundal  
**Contact:** sefaaltundal@gmail.com  
**Repository:** https://github.com/sefahmet/LandBaseGreeneryIndex