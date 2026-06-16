FROM python:3.13-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    libnss3 libnspr4 libdbus-1-3 libatk1.0-0 \
    libatk-bridge2.0-0 libcups2 libdrm2 libxkbcommon0 \
    libxcomposite1 libxdamage1 libxext6 libxfixes3 \
    libxrandr2 libgbm1 libpango-1.0-0 libpangocairo-1.0-0 \
    libcairo2 libxcb1 libxcursor1 libxi6 libxinerama1 \
    libxss1 libxtst6 fonts-liberation libappindicator3-1 \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
RUN playwright install chromium

COPY . .
RUN mkdir -p reports/screenshots

ENV PYTHONUNBUFFERED=1
ENV HEADLESS=true

CMD ["pytest", "features/", "-v", "--html=reports/report.html", "--self-contained-html"]