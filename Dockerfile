# Dockerfile
# Use a Python image with uv pre-installed (Debian-based for better compatibility)
FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim

# Install the project into `/app`
WORKDIR /app

# Copy project files
COPY . /app

# Install dependencies
RUN uv sync --no-dev

# Run the application using uv run for stdio
CMD ["uv", "run", "python", "main.py"]