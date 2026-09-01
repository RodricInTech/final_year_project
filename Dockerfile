FROM python:3.10-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Install build tools for any packages that need compilation
RUN apt-get update \
    && apt-get install -y --no-install-recommends build-essential gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install (ignore any 'python==' line in requirements)
COPY requirements.txt /app/requirements.txt
RUN pip install --upgrade pip \
    && grep -v "^python==" /app/requirements.txt > /app/requirements_filtered.txt \
    && pip install -r /app/requirements_filtered.txt

# Copy project
COPY . /app

# Create directories used at runtime
RUN mkdir -p /app/results /app/logs

# Expose nothing by default; this is a CLI application

# Default command — user can override with docker run CMD or docker-compose
CMD ["python", "main.py", "--mode", "all"]
