# Data Directory

This directory is for storing your input data files.

## Required Files

Place your data files here before running the application:

### 1. Street Network Graph
- **Format:** GraphML (`.graphml`)
- **Example:** `street_network.graphml`, `city_walk.graphml`
- **How to generate:** Use OSMnx to download and save street networks

```python
import osmnx as ox
G = ox.graph_from_place("Your City, Country", network_type="walk")
ox.save_graphml(G, "Data/street_network.graphml")
```

### 2. Land Use Data
- **Formats:** Shapefile (`.shp`), GeoPackage (`.gpkg`), or GeoJSON (`.geojson`)
- **Example:** `landuse.shp`, `land_cover.gpkg`
- **Required attributes:** Must contain a column with land use classifications

**Note for Shapefiles:** Make sure all components are present:
- `.shp` - geometry file
- `.shx` - index file
- `.dbf` - attribute data
- `.prj` - projection information
- `.cpg` - character encoding (optional)

## Data Sources

### Street Networks
- [OpenStreetMap](https://www.openstreetmap.org/) via OSMnx
- Local transportation department GIS data

### Land Use/Land Cover
- [OpenStreetMap Land Use](https://wiki.openstreetmap.org/wiki/Land_use)
- [CORINE Land Cover](https://land.copernicus.eu/pan-european/corine-land-cover) (Europe)
- [National Land Cover Database](https://www.usgs.gov/centers/eros/science/national-land-cover-database) (USA)
- Local government GIS portals
- [Global Urban Footprint](https://www.dlr.de/eoc/en/desktopdefault.aspx/tabid-9628/16557_read-40454/)

## Example Data Structure

```
Data/
├── README.md (this file)
├── bonn_network.graphml
├── bonn_landuse.shp
├── bonn_landuse.shx
├── bonn_landuse.dbf
├── bonn_landuse.prj
└── bonn_landuse.cpg
```

## Data Requirements

### Street Network
- Must be a valid NetworkX MultiDiGraph
- Should have CRS (Coordinate Reference System) information
- Edges should represent street segments

### Land Use
- Must contain polygon geometries
- Must have a column with land use classifications
- Should have CRS information (will be automatically aligned)

## Gitignore

Data files are excluded from version control by default (`.gitignore`).
Only commit small example datasets if needed for demonstration.

## Need Help?

See the main [USAGE_GUIDE.md](../USAGE_GUIDE.md) for detailed instructions on:
- How to download data
- How to prepare data
- How to run the application