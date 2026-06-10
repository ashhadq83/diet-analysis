# Use Python 3.10 as the base image
FROM python:3.10-slim

# Set working directory inside container
WORKDIR /app

# Copy requirements first (for better caching)
COPY requirements.txt .

# Install Python packages
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY data_analysis.py .
COPY All_Diets.csv .

# Command to run when container starts
CMD ["python", "data_analysis.py"]
