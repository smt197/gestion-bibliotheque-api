FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Ensure data file is persistent or has permissions if mounted
RUN touch livres.json && chmod 666 livres.json

EXPOSE 8000

CMD sh -c "uvicorn api:app --host 0.0.0.0 --port ${PORT:-8000}"
