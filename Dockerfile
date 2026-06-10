FROM python:3.11-slim
WORKDIR /app
COPY . /app
RUN pip install --no-cache-dir -r requirements.txt
# Run the ETL by default
CMD ["python", "-m", "automarket.src.etl"]
