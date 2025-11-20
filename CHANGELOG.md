# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2024-11-21

### Added
- Initial release of modular LandBase Greenery Index application
- Interactive GUI workflow for file selection and parameter configuration
- Modular architecture with 11 focused Python modules
- Data loading module for GraphML and geospatial formats (Shapefile, GeoPackage, GeoJSON)
- Automatic CRS (Coordinate Reference System) alignment between datasets
- Spatial intersection analysis using GeoPandas
- Binary scoring system (0 or 1) for street network edges
- Command-line interface with argument support
- Programmatic API for batch processing
- Comprehensive documentation (README, Usage Guide, Project Structure)
- Test scripts and verification tools
- GitHub Actions workflow for CI/CD
- Contributing guidelines
- MIT License

### Features
- **File Selection Window**: Browse and select input files
- **Column Selection Window**: Choose land use classification column
- **Value Selection Window**: Multi-select green space types
- **Graph Processor**: Core scoring algorithm with spatial join
- **CRS Handler**: Automatic coordinate system transformation
- **Data Loader**: Support for multiple geospatial formats
- **Save Dialog**: Export results with statistics

### Documentation
- Comprehensive README.md with quick start guide
- Detailed USAGE_GUIDE.md with examples and troubleshooting
- Technical PROJECT_STRUCTURE.md for developers
- TEST_REPORT.md with validation results
- CONTRIBUTING.md with contribution guidelines
- Data directory README with data source information

### Performance
- Efficient processing of large street networks (80,000+ nodes)
- Spatial join optimization for thousands of polygons
- Memory-efficient edge-to-GeoDataFrame conversion

### Compatibility
- Python 3.7+
- Cross-platform support (Windows, macOS, Linux)
- OSMnx 1.2.0+
- GeoPandas 0.10.0+
- NetworkX 2.6.0+

## [Unreleased]

### Planned Features
- Weighted scoring system based on green space types
- Buffer-based analysis (proximity scoring)
- Batch processing for multiple cities
- Unit tests for core modules
- Web-based interface
- Additional export formats (CSV, GeoJSON)
- Visualization tools
- Configuration file support

---

## Version History

### Version Numbering

This project uses [Semantic Versioning](https://semver.org/):
- MAJOR version for incompatible API changes
- MINOR version for backwards-compatible functionality additions
- PATCH version for backwards-compatible bug fixes

### Links

- [Repository](https://github.com/sefahmet/LandBaseGreeneryIndex)
- [Issues](https://github.com/sefahmet/LandBaseGreeneryIndex/issues)
- [Pull Requests](https://github.com/sefahmet/LandBaseGreeneryIndex/pulls)

---

**Note:** This changelog is maintained by the project maintainers. For detailed commit history, see the [GitHub repository](https://github.com/sefahmet/LandBaseGreeneryIndex/commits/main).