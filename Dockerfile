FROM python:3.11-slim

LABEL maintainer="teeeteee23"
LABEL description="OpenClaw — Self-hosted AI Agent Platform"

WORKDIR /app

# System dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source
COPY . .

# Create workspace and memory directories
RUN mkdir -p /app/workspace /app/memory

# Health check endpoint
EXPOSE 5005

CMD ["python", "main.py"]
