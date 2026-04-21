# Use a lean base image to save RAM
FROM python:3.11-slim

# Set our working directory
WORKDIR /app

# Copy requirements first (takes advantage of Docker caching)
COPY requirements.txt .

# Install dependencies without keeping the bloated cache
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of our source code
COPY src/ ./src/

# Tell the container to run our master script
CMD ["python", "src/main.py"]
