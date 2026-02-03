FROM python:3.11-slim

# Install git to handle submodules
RUN apt-get update && apt-get install -y --no-install-recommends \
    git \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy the entire project including .git and .gitmodules
COPY . .

# Initialize and update submodules to the latest remote tracking branches
# This ensures that a fresh build always pulls the newest code from sub-repos
RUN git submodule update --init --recursive --remote

# Install dependencies
RUN pip install --no-cache-dir .

ENV PYTHONUNBUFFERED=1
EXPOSE 8000

# Run in HTTP mode
CMD ["python", "src/server.py", "--mode", "http", "--port", "8000"]
