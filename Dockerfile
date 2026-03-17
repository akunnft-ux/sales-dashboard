# Base image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Upgrade pip dulu
RUN pip install --upgrade pip

# Install numpy dulu secara terpisah (fix binary compatibility)
RUN pip install --no-cache-dir numpy==1.26.4

# Copy requirements
COPY requirements.txt .

# Install semua dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy semua file
COPY . .

# Expose port
EXPOSE 8050

# Run app
CMD ["gunicorn", "--bind", "0.0.0.0:8050", "--workers", "1", "--timeout", "120", "app.app:server"]
