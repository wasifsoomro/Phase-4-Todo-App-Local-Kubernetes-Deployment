# Multi-stage build for FastAPI backend
FROM python:3.11-alpine AS base

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Install system dependencies
RUN apk add --no-cache \
    gcc \
    musl-dev \
    libffi-dev \
    postgresql-dev \
    curl

# Create a non-root user
RUN addgroup -g 1001 -S fastapi && adduser -S fastapi -u 1001 -G fastapi

# Install Python dependencies
FROM base AS dependencies

WORKDIR /app

# Create the app directory and set ownership for the user
RUN mkdir -p /app && chown -R fastapi:fastapi /app

# Switch to the non-root user for installing dependencies
USER fastapi

# Copy requirements file
COPY requirements.txt ./

# Install Python dependencies with caching to speed up builds
RUN pip install --user --no-cache-dir --retries 3 --timeout 60 -r requirements.txt

# Copy project
FROM base AS runtime

WORKDIR /app

# Create the app directory
RUN mkdir -p /app

# Copy the dependencies from the dependencies stage as they were installed (in user's home directory)
COPY --from=dependencies --chown=fastapi:fastapi /home/fastapi/.local /home/fastapi/.local

# Set PYTHONPATH to include the app directory and the user's Python packages
ENV PYTHONPATH="/app:/home/fastapi/.local/lib/python3.11/site-packages"

# Set PATH to include user binaries (where pip installs executables)
ENV PATH="/home/fastapi/.local/bin:/usr/local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"

# Copy the project source code
COPY . ./

# Change ownership of the app directory to the fastapi user
RUN chown -R fastapi:fastapi /app

# Switch to the non-root user
USER fastapi

# Expose port 8000
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
  CMD curl -f http://localhost:8000/health || wget --no-verbose --tries=1 --spider http://localhost:8000/health || exit 1

# Run the application with uvicorn
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]