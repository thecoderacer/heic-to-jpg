FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    libheif-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python packages
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the conversion script
COPY convert.py .

# Create directories for input/output
RUN mkdir -p /app/input /app/output

# Set default command
CMD ["python", "convert.py", "/app/input", "/app/output"]
