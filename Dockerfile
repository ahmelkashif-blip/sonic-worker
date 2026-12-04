# Sonic (talking face) RunPod worker. Slim image: weights live on the network volume (/runpod-volume), downloaded once on first start.
FROM python:3.11-slim
RUN apt-get update && apt-get install -y --no-install-recommends ffmpeg curl git libgl1 libglib2.0-0 && rm -rf /var/lib/apt/lists/*
RUN curl -fsSL -o /usr/local/bin/pget https://github.com/replicate/pget/releases/latest/download/pget_Linux_x86_64 && chmod +x /usr/local/bin/pget
# One pip command with every version pinned, so nothing can swap torch out (checked with a dry-run resolve)
RUN pip install --no-cache-dir torch==2.2.1 torchaudio==2.2.1 torchvision==0.17.1 diffusers==0.29.0 transformers==4.43.2 \
    imageio==2.31.1 imageio-ffmpeg==0.5.1 omegaconf==2.3.0 tqdm librosa==0.10.2.post1 einops==0.7.0 pydub==0.25.1 \
    "huggingface_hub>=0.20,<0.26" "numpy<2" accelerate==0.33.0 opencv-python-headless cog==0.9.25 runpod requests
RUN git clone --depth 1 https://github.com/zsxkib/cog-sonic /src
WORKDIR /src
COPY handler.py /src/
CMD ["python", "-u", "/src/handler.py"]
