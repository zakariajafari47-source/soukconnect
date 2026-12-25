FROM python:3.15-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
COPY requirements-runtime.txt .
RUN python -m pip install --no-cache-dir -r requirements-runtime.txt
COPY soukconnect/ soukconnect/
COPY donnees/ donnees/
COPY web/ web/
USER 1000
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD ["python", "-c", "import urllib.request as r; r.urlopen('http://127.0.0.1:8000/api/v1/produits', timeout=3).close()"]
CMD ["uvicorn", "soukconnect.api:app", "--host", "0.0.0.0", "--port", "8000"]
