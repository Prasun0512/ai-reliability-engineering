FROM python:3.11-slim
WORKDIR /app
COPY src ./src
COPY tests ./tests
CMD ["python", "-m", "src.demo"]
