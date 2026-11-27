# syntax=docker/dockerfile:1
FROM python:3.11-slim

# Install system dependencies for LightGBM, scikit-learn, and NumPy
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    gfortran \
    libgomp1 \
    libopenblas-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy requirements and install Python dependencies
COPY backend/requirements.txt .
RUN pip install --no-cache-dir --upgrade pip setuptools wheel && \
    pip install --no-cache-dir -r requirements.txt

# Copy application code (excluding .venv if exists)
COPY backend ./backend
COPY run.py .
COPY Procfile .

# Expose port (Railway will set PORT env var)
EXPOSE 3000

# Run the application
CMD ["python", "run.py"]
