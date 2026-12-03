# RunPod handler: input {image_url, audio_url, dynamic_scale?, inference_steps?, min_resolution?, seed?}
# output {video_base64} (mp4)
import os, base64, tempfile, requests, runpod
from cog import Path
from predict import Predictor

P = Predictor(); P.setup()

def get(url, suffix):
    r = requests.get(url, timeout=120); r.raise_for_status()
    f = tempfile.NamedTemporaryFile(delete=False, suffix=suffix); f.write(r.content); f.close(); return f.name

def handler(job):
    i = job["input"]
    img = get(i["image_url"], ".png"); aud = get(i["audio_url"], ".wav")
    out = P.predict(image=Path(img), audio=Path(aud),
                    dynamic_scale=float(i.get("dynamic_scale", 1.0)),
                    min_resolution=int(i.get("min_resolution", 512)),
                    inference_steps=int(i.get("inference_steps", 25)),
                    keep_resolution=bool(i.get("keep_resolution", False)),
                    seed=i.get("seed"))
    return {"video_base64": base64.b64encode(open(str(out), "rb").read()).decode()}

runpod.serverless.start({"handler": handler})
