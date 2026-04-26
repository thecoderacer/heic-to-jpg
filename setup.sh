#!/bin/bash

# HEIC to JPG Converter - Setup and Test Script

echo "🚀 HEIC to JPG Converter Setup"
echo "================================"

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

echo "✅ Docker found: $(docker --version)"

# Create directories if they don't exist
mkdir -p input output
echo "✅ Created input/ and output/ directories"

# Build Docker image
echo "📦 Building Docker image..."
docker build -t heic-converter .

if [ $? -eq 0 ]; then
    echo "✅ Docker image built successfully!"
    echo ""
    echo "📝 Next steps:"
    echo "1. Place your HEIC files in the 'input' directory"
    echo "2. Run: docker-compose up"
    echo "   Or: docker run --rm -v \$(pwd)/input:/app/input -v \$(pwd)/output:/app/output heic-converter"
    echo ""
    echo "💡 For single file conversion:"
    echo "   docker run --rm -v \$(pwd)/input:/app/input -v \$(pwd)/output:/app/output heic-converter python convert.py /app/input/your_file.heic /app/output/your_file.jpg"
else
    echo "❌ Docker build failed. Please check the error messages above."
    exit 1
fi
