FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir '.[test]'
CMD ["pytest", "-m", "not semantic", "--junitxml=reports/offline.xml"]
