
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY backend/ ./backend/

EXPOSE 5001

CMD ["python", "backend/app.py"]

# docker build -t account-service .
# docker run -p 5001:5001 account-service