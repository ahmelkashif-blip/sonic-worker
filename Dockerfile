# Sonic (talking face) as a RunPod Serverless worker. Weights are baked in at build time.
FROM python:3.11-slim
RUN apt-get update && apt-get install -y --no-install-recommends ffmpeg curl git libgl1 libglib2.0-0 && rm -rf /var/lib/apt/lists/*
RUN curl -fsSL -o /usr/local/bin/pget https://github.com/replicate/pget/releases/latest/download/pget_Linux_x86_64 && chmod +x /usr/local/bin/pget
RUN pip install --no-cache-dir torch==2.2.1 torchaudio==2.2.1 torchvision==0.17.1 --index-url https://download.pytorch.org/whl/cu121
RUN pip install --no-cache-dir diffusers==0.29.0 transformers==4.43.2 imageio==2.31.1 imageio-ffmpeg==0.5.1 omegaconf==2.3.0 \
    tqdm librosa==0.10.2.post1 einops==0.7.0 pydub==0.25.1 "huggingface_hub>=0.20.0,<0.26" "numpy<2" accelerate \
    opencv-python-headless cog runpod requests
RUN git clone --depth 1 https://github.com/zsxkib/cog-sonic /src
WORKDIR /src
COPY fetch_weights.py handler.py /src/
RUN python fetch_weights.py
RUN pip install --no-cache-dir --force-reinstall --no-deps torch==2.2.1 torchaudio==2.2.1 torchvision==0.17.1 --index-url https://download.pytorch.org/whl/cu121
CMD ["python", "-u", "/src/handler.py"]
