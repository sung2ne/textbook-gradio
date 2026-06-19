FROM python:3.12-slim

WORKDIR /app

# 시스템 패키지 설치 (필요한 경우)
# RUN apt-get update && apt-get install -y libgl1 && rm -rf /var/lib/apt/lists/*

# 의존성 파일만 먼저 복사 (Docker 레이어 캐시 활용)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 앱 파일 복사
COPY . .

# Gradio 기본 포트
EXPOSE 7860

CMD ["python", "app.py"]
