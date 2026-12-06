FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    APP_ENV=production \
    STATIC_FOLDER=/app/static

WORKDIR /app

RUN useradd --create-home --shell /bin/bash appuser

COPY requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/
COPY database/ ./database/
COPY static/ ./static/

RUN chown -R appuser:appuser /app
USER appuser

EXPOSE 5005

HEALTHCHECK --interval=10s --timeout=3s --start-period=10s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5005/health')" || exit 1

CMD ["python", "-m", "src.api.app"]
