FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY rag_engine.py main.py .

# Warm the model cache into the image so the first real request isn't
# also paying for the download -- comment out to keep the image smaller
# and download on first run instead.
RUN python -c "from rag_engine import RAGEngine; RAGEngine()"

EXPOSE 8000
ENV APP_API_KEY=dev-only-key-change-me
ENV RATE_LIMIT_PER_MINUTE=20

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
