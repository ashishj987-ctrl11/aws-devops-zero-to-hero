#!/bin/bash
set -e

CONTAINER_NAME="cloud-telemetry-container"

echo "Checking for existing container: $CONTAINER_NAME"
if [ "$(docker ps -aq -f name=^/${CONTAINER_NAME}$)" ]; then
    echo "Stopping and removing existing container..."
    docker stop "$CONTAINER_NAME"
    docker rm "$CONTAINER_NAME"
    echo "Old container removed."
else
    echo "No existing container found. Skipping cleanup."
fi
