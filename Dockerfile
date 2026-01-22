FROM python:3.11-slim

WORKDIR /app

# Копиране на requirements файла
COPY requirements.txt .

# Инсталиране на зависимостите
RUN pip install --no-cache-dir -r requirements.txt

# Копиране на приложението
COPY strategy_pattern.py .
COPY tests/ tests/

# Команда по подразбиране
CMD ["python", "strategy_pattern.py"]
