# Base image
FROM python:3.11

# Create app directory
WORKDIR /app

# Copy requirements first (for caching)
COPY requirements.txt .


# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy all app files
COPY . .

# Expose FastAPI port
EXPOSE 8000
EXPOSE 8501
# Start FastAPI server
CMD ["bash", "-c", "uvicorn main:app --host 0.0.0.0 --port 8000 & streamlit run frontend.py --server.port=8501 --server.address=0.0.0.0"]