FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN python -m pip install --no-cache-dir -r requirements.txt
COPY analyze.py .
COPY data/ data/
ENTRYPOINT ["python", "analyze.py"]
