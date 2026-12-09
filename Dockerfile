FROM python:3.12-slim

# Node 22 for gwr (Gemini reverse alpha blending)
RUN apt-get update && apt-get install -y --no-install-recommends curl ca-certificates libgl1 libglib2.0-0 \
    && curl -fsSL https://deb.nodesource.com/setup_22.x | bash - \
    && apt-get install -y --no-install-recommends nodejs \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY package.json ./
RUN npm install --omit=dev && npm cache clean --force

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY cleaner ./cleaner
ENV PATH="/app/node_modules/.bin:${PATH}" PYTHONUNBUFFERED=1
EXPOSE 8000
CMD ["uvicorn", "cleaner.web:app", "--host", "0.0.0.0", "--port", "8000"]
