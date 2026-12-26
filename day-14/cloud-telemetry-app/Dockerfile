# Use a lightweight, actively supported Python base image
FROM python:3.11-slim

# Set the working directory inside the container
WORKDIR /app

# Copy and install dependencies first (optimizes Docker layer caching)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application code into the container
COPY app.py .

# Set 12-Factor App environment variables for the telemetry dashboard
ENV APP_VERSION="1.0.0"
ENV ENVIRONMENT="Production"

# Expose port 5000 for the Flask microservice
EXPOSE 5000

# Run the Flask application
CMD ["python", "app.py"]
