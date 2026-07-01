# Small, fast-building image for a demo API - no compiled deps needed.
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY main.py .

EXPOSE 8000

# --host 0.0.0.0 is required so the process is reachable from outside the
# container (Docker port mapping, Kubernetes Service).
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
