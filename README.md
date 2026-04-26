# HEIC to JPG Converter

Docker-based HEIC to JPG image converter using Python.

## Features

- Convert single HEIC files to JPG
- Batch convert entire directories
- Customizable JPG quality
- Docker containerized for easy deployment

## Prerequisites

- Docker installed on your system
- Docker Compose (optional, for easier usage)

## Quick Start

### 1. Build the Docker image

```bash
docker build -t heic-converter .
```

### 2. Prepare your files

Create an `input` directory and place your HEIC files there:

```bash
mkdir -p input output
cp your_images/*.heic input/
```

### 3. Run the converter

#### Using Docker Compose (Recommended)

```bash
docker-compose up
```

#### Using Docker directly

```bash
docker run --rm \
  -v $(pwd)/input:/app/input \
  -v $(pwd)/output:/app/output \
  heic-converter
```

## Usage Examples

### Convert single file

```bash
docker run --rm \
  -v $(pwd)/input:/app/input \
  -v $(pwd)/output:/app/output \
  heic-converter python convert.py /app/input/image.heic /app/output/image.jpg
```

### Convert directory with custom quality

```bash
docker run --rm \
  -v $(pwd)/input:/app/input \
  -v $(pwd)/output:/app/output \
  heic-converter python convert.py /app/input /app/output 90
```

### Run Python script directly (without Docker)

```bash
# Install dependencies
pip install -r requirements.txt

# Convert single file
python convert.py image.heic output.jpg

# Convert directory
python convert.py ./heic_images ./jpg_images

# Convert with custom quality
python convert.py image.heic output.jpg 90
```

## Directory Structure

```
heic-to-jpg/
├── convert.py           # Main conversion script
├── Dockerfile           # Docker image definition
├── docker-compose.yml   # Docker Compose configuration
├── requirements.txt    # Python dependencies
├── input/              # Place HEIC files here
└── output/             # Converted JPG files appear here
```

## Options

- **Quality**: JPG quality (1-100, default 95)
- **Input**: HEIC file or directory
- **Output**: JPG file or directory (optional)

## Troubleshooting

### No HEIC files found

Make sure your HEIC files are in the `input` directory and have the `.heic` or `.HEIC` extension.

### Permission errors

Ensure the `input` and `output` directories have proper write permissions:

```bash
chmod -R 755 input output
```

### Docker build fails

Try rebuilding without cache:

```bash
docker build --no-cache -t heic-converter .
```

## License

MIT
