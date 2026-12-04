# RunPod handler: input {image_url, audio_url or audio_base64, dynamic_scale?, inference_steps?, min_resolution?, seed?}
# output {video_base64} (mp4)
import os, subprocess, base64, tempfile, requests, runpod
from cog import Path
# keep weights on a network volume if attached, so they download only once
if os.path.isdir("/runpod-volume"):
    os.makedirs("/runpod-volume/sonic-checkpoints", exist_ok=True)
    if not os.path.islink("/src/checkpoints"):
        import shutil; shutil.rmtree("/src/checkpoints", ignore_errors=True)
        os.symlink("/runpod-volume/sonic-checkpoints", "/src/checkpoints")
os.chdir("/src")
from predict import Predictor

P = Predictor(); P.setup()

def get(url, suffix):
    r = requests.get(url, timeout=120); r.raise_for_status()
    f = tempfile.NamedTemporaryFile(delete=False, suffix=suffix); f.write(r.content); f.close(); return f.name

def handler(job):
    i = job["input"]
    img = get(i["image_url"], ".png")
    if i.get("audio_base64"):
        f = tempfile.NamedTemporaryFile(delete=False, suffix=".bin"); f.write(base64.b64decode(i["audio_base64"])); f.close(); raw = f.name
    else:
        raw = get(i["audio_url"], ".bin")
    aud = raw + ".wav"
    subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-i", raw, "-ac", "1", "-ar", "16000", aud])
    out = P.predict(image=Path(img), audio=Path(aud),
                    dynamic_scale=float(i.get("dynamic_scale", 1.0)),
                    min_resolution=int(i.get("min_resolution", 512)),
                    inference_steps=int(i.get("inference_steps", 25)),
                    keep_resolution=bool(i.get("keep_resolution", False)),
                    seed=i.get("seed"))
    return {"video_base64": base64.b64encode(open(str(out), "rb").read()).decode()}

runpod.serverless.start({"handler": handler})
