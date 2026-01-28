# Use official Python image
FROM python:3.10-slim

# Set working directory inside container
WORKDIR /app

# Copy requirements first (better caching)
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy all project files
COPY . .

# Create directory for templates if it doesn't exist
RUN mkdir -p templates

# Expose Flask port
EXPOSE 5000

# Run the Flask app
CMD ["python", "main.py"]