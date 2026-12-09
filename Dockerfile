FROM python:3.12
WORKDIR /app
COPY . .
CMD ["python", "batch_calculator.py", "data/normal.csv", "results.csv"]
