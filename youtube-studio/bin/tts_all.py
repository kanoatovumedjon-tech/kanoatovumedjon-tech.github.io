import sys, json, importlib.util, soundfile as sf, numpy as np
from kokoro_onnx import Kokoro
models, spec_path, outdir, voice, speed = sys.argv[1:6]
spec = importlib.util.spec_from_file_location("s", spec_path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
k = Kokoro(f"{models}/kokoro-v1.0.int8.onnx", f"{models}/voices-v1.0.bin")
durs = []
for i, s in enumerate(m.SCENES):
    a, sr = k.create(s["say"], voice=voice, speed=float(speed), lang="en-us")
    pad = np.zeros(int(sr*0.35), dtype=a.dtype)
    a = np.concatenate([np.zeros(int(sr*0.1), dtype=a.dtype), a, pad])
    sf.write(f"{outdir}/s{i:02d}.wav", a, sr); durs.append(round(len(a)/sr, 3))
    print(i, durs[-1], flush=True)
json.dump(durs, open(f"{outdir}/durs.json","w")); print("TOTAL", round(sum(durs),1))
