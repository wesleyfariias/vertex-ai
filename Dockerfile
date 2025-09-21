FROM python:3.11-slim
WORKDIR /app

# Evita .pyc e buffer de stdout/stderr
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Dependências
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Código
COPY . .

# Porta padrão do Cloud Run
ENV PORT=8080

# Inicia o FastAPI do ADK
CMD ["uvicorn","main:app","--host","0.0.0.0","--port","8080"]