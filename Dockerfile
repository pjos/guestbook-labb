# Basimage – officiell Python slim
FROM python:3.12-slim

# Installera beroenden
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Kopiera källkoden
COPY app .

# Exponera port 5000 (Flask default)
EXPOSE 5000

# Starta servern i produktionsläge (gunicorn)
CMD ["python", "app.py"]