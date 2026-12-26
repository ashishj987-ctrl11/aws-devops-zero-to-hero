#!/bin/bash
set -e

DOCKER_IMAGE="<YOUR_DOCKERHUB_USERNAME>/cloud-telemetry-app:latest"

echo "Pulling latest Docker image: $DOCKER_IMAGE"
docker pull "$DOCKER_IMAGE"

echo "Starting new container on port 5000..."
docker run -d \
  --name cloud-telemetry-container \
  --restart unless-stopped \
  -p 5000:5000 \
  -e ENVIRONMENT="Production" \
  -e APP_VERSION="1.0.0" \
  "$DOCKER_IMAGE"

echo "Container started successfully."
