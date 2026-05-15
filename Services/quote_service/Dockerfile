FROM python:3.14-slim

WORKDIR /app

COPY requirement_quote.txt .
RUN pip install --no-cache-dir -r requirement_quote.txt

COPY quote.py .

EXPOSE 5002

CMD ["python", "quote.py"]
