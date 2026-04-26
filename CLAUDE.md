# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Docker-based HEIC to JPG image converter built with Python. It provides both single-file and batch conversion capabilities with customizable quality settings.

## Architecture

The project follows a simple, containerized architecture:

- **Core Logic**: `convert.py` contains all conversion logic with two main functions:
  - `convert_heic_to_jpg()`: Handles single file conversion
  - `convert_directory()`: Handles batch directory conversion
- **Image Processing**: Uses Pillow with pillow-heif plugin for HEIC/HEIF format support
- **Containerization**: Docker and Docker Compose for consistent deployment
- **File I/O**: Uses pathlib for cross-platform path handling

The script automatically detects whether input is a file or directory and routes accordingly. Quality parameter is optional and defaults to 95.

## Development Commands

### Local Development (Python)
```bash
# Install dependencies
pip install -r requirements.txt

# Convert single file
python convert.py image.heic output.jpg

# Convert directory
python convert.py ./input ./output

# Convert with custom quality
python convert.py image.heic output.jpg 90
```

### Docker Development
```bash
# Build Docker image
docker build -t heic-converter .

# Run with Docker Compose (recommended)
docker-compose up

# Run with Docker directly
docker run --rm -v $(pwd)/input:/app/input -v $(pwd)/output:/app/output heic-converter

# Run with custom quality
docker run --rm -v $(pwd)/input:/app/input -v $(pwd)/output:/app/output heic-converter python convert.py /app/input /app/output 90
```

### Setup and Testing
```bash
# Quick setup script
./setup.sh

# Rebuild Docker image without cache
docker build --no-cache -t heic-converter .
```

## Key Implementation Details

- **HEIC Support**: Requires `pillow-heif` library and system `libheif-dev` package
- **Color Space Conversion**: Automatically converts RGBA to RGB for JPG compatibility
- **File Extensions**: Supports `.heic`, `.HEIC`, `.heif`, `.HEIF` extensions
- **Error Handling**: Graceful error handling with user-friendly messages
- **Directory Creation**: Automatically creates output directories if they don't exist

## Directory Structure

```
heic-to-jpg/
├── convert.py           # Main conversion script
├── Dockerfile           # Docker image definition
├── docker-compose.yml   # Docker Compose configuration
├── requirements.txt    # Python dependencies
├── setup.sh            # Setup and test script
├── input/              # Place HEIC files here
└── output/             # Converted JPG files appear here
```

## Common Patterns

- **Path Handling**: Always use `pathlib.Path` for cross-platform compatibility
- **Quality Parameter**: Expects integer 1-100, defaults to 95
- **Output Generation**: If output path not provided, generates from input path with `.jpg` extension
- **Batch Processing**: Processes all matching extensions in directory recursively