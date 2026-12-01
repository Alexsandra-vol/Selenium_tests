FROM python:3.12-slim

WORKDIR /tests

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY test_docker.py .

CMD ["pytest", "-v", "test_docker.py"]