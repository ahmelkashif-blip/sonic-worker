# Download all Sonic weights into /src/checkpoints at build time (same files predict.py uses)
import os, predict as p
os.makedirs(p.MODEL_CACHE, exist_ok=True)
for f in ["RIFE.tar", "Sonic.tar", "models--LeonJoe13--Sonic.tar", "models--openai--whisper-tiny.tar",
          "models--stabilityai--stable-video-diffusion-img2vid-xt.tar", "stable-video-diffusion-img2vid-xt.tar",
          "whisper-tiny.tar", "yoloface_v5m.pt"]:
    d = os.path.join(p.MODEL_CACHE, f)
    if not os.path.exists(d.replace(".tar", "")):
        p.download_weights(p.BASE_URL + f, d)
print("weights ready")
