
# Use an official Python image
FROM python:3.14-slim

# Set the working directory
WORKDIR /app

# Copy dependencies
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY check.py .
COPY sites.txt .

# Set default environment variables
ENV TIMEOUT=5
ENV SITES_FILE=/app/sites.txt
ENV RESULTS_FILE=/app/results/history.json

# Run the Python application
CMD ["python", "check.py"]
