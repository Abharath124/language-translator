# -----------------------------
# Dockerfile for Flask Translator
# -----------------------------

FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Copy dependency list
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy all files
COPY . .

# Expose Flask port (Hugging Face default)
EXPOSE 7860

# Set environment variable placeholder
ENV API_KEY=""

# Start the Flask app (Hugging Face expects port 7860)
CMD ["python", "app.py"]
