FROM python:3.10-slim

WORKDIR /app
COPY . .

# 先安装 PyTorch（CPU 版）
RUN pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu

# 安装其他依赖
RUN pip install -r requirements.txt

# 预下载模型（避免启动时失败）
RUN python -c "from transformers import AutoTokenizer; AutoTokenizer.from_pretrained('Tencent/HY-MT1.5-1.8B')"

EXPOSE 8080
CMD ["python", "app.py"]