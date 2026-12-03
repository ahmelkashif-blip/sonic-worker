# Download Sonic weights at build time, same commands as predict.py setup(), without importing torch/sonic
import os, subprocess
os.chdir("/src")
CACHE = "checkpoints"
BASE = "https://weights.replicate.delivery/default/sonic/checkpoints/"
os.makedirs(CACHE, exist_ok=True)
for f in ["RIFE.tar", "Sonic.tar", "models--LeonJoe13--Sonic.tar", "models--openai--whisper-tiny.tar",
          "models--stabilityai--stable-video-diffusion-img2vid-xt.tar", "stable-video-diffusion-img2vid-xt.tar",
          "whisper-tiny.tar", "yoloface_v5m.pt"]:
    dest = os.path.join(CACHE, f)
    if os.path.exists(dest.replace(".tar", "")):
        continue
    cmd = ["pget", "-vf" + ("x" if ".tar" in f else ""), BASE + f, dest]
    print("RUN", " ".join(cmd), flush=True)
    subprocess.check_call(cmd, close_fds=False)
print("weights ready", flush=True)
