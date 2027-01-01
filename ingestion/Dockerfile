FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY ingestion ./ingestion
COPY scripts ./scripts

ENV PYTHONPATH=/app

CMD [ "python","-m", "scripts.run_weather" ]