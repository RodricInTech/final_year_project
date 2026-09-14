# Containerization Guide

This project already includes a Docker setup for running the Adaptive Cyber Defense System (ACDS) in a reproducible containerized environment.

## Overview

The repository contains:

- `Dockerfile` — defines the Python runtime and installs project dependencies
- `docker-compose.yml` — configures the service and bind mounts for local project folders

The default container command runs:

```bash
python main.py --mode all
```

This executes the full training and evaluation pipeline inside the container.

## Prerequisites

Before running the project in Docker, make sure you have:

- Docker installed and running
- Docker Compose available (usually bundled with Docker Desktop or installed separately on Linux)

Check your installation:

```bash
docker --version
docker compose version
```

## Project Structure Used by Docker

The compose file mounts the following folders into the container:

- `./data:/app/data`
- `./results:/app/results`
- `./logs:/app/logs`

This ensures that generated models, reports, and logs remain available on your host machine.

## Run with Docker Compose

From the project root:

```bash
cd /home/rodric-chadza/Documents/all_projects/final_year_project
docker compose up --build
```

This command:

1. Builds the image from the `Dockerfile`
2. Creates the container service defined in `docker-compose.yml`
3. Starts the application in the default `all` mode

To stop the container:

```bash
docker compose down
```

To rebuild without cache:

```bash
docker compose up --build --force-recreate
```

## Run Manually with Docker

You can also run the image directly:

```bash
cd /home/rodric-chadza/Documents/all_projects/final_year_project

docker build -t acds .

docker run --rm \
  -v "$(pwd)/data:/app/data" \
  -v "$(pwd)/results:/app/results" \
  -v "$(pwd)/logs:/app/logs" \
  acds python main.py --mode all
```

## Available Execution Modes

The application supports the following CLI modes in `main.py`:

```bash
docker run --rm \
  -v "$(pwd)/data:/app/data" \
  -v "$(pwd)/results:/app/results" \
  -v "$(pwd)/logs:/app/logs" \
  acds python main.py --mode train
```

```bash
docker run --rm \
  -v "$(pwd)/data:/app/data" \
  -v "$(pwd)/results:/app/results" \
  -v "$(pwd)/logs:/app/logs" \
  acds python main.py --mode test
```

```bash
docker run --rm \
  -v "$(pwd)/data:/app/data" \
  -v "$(pwd)/results:/app/results" \
  -v "$(pwd)/logs:/app/logs" \
  acds python main.py --mode simulate
```

## Inspect Logs

To view container logs after starting with Compose:

```bash
docker compose logs -f
```

To inspect a specific service:

```bash
docker compose logs -f acds
```

## Notes

- The container is intended for command-line execution and does not expose a web interface.
- Output files are written to the local `results/` and `logs/` directories so they are easy to inspect outside the container.
- If the project dependencies change, rebuild the image to ensure the container matches the current environment.

## Troubleshooting

### Docker build fails

Ensure Docker is running and that the repository root contains the required files:

```bash
ls
```

You should see `Dockerfile`, `docker-compose.yml`, `requirements.txt`, and `main.py`.

### Container runs but no output is created

Check that the mounted directories exist locally:

```bash
mkdir -p data results logs
```

Then rerun the container.

### Permission issues on generated files

On Linux, files created by Docker may be owned by the root user. To fix this, run:

```bash
sudo chown -R $USER:$USER results logs
```

## Quick Start Summary

```bash
cd /home/rodric-chadza/Documents/all_projects/final_year_project
docker compose up --build
```

This is the easiest way to run the application in a container.
