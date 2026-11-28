FROM python:3.12-slim

WORKDIR /srv
ENV PYTHONUNBUFFERED=1 \
    DB_PATH=/data/hopnato.db

COPY requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# obsah repa jde do /srv/app, takže balíček zůstává "app" a main je app.main:app
COPY . ./app

EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s \
  CMD python -c "import urllib.request,sys; sys.exit(0 if urllib.request.urlopen('http://127.0.0.1:8000/healthz').status==200 else 1)"

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
