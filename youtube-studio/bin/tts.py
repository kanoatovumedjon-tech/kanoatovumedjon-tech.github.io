import sys, soundfile as sf
from kokoro_onnx import Kokoro
models, voice, speed, text_file, out = sys.argv[1:6]
k = Kokoro(f"{models}/kokoro-v1.0.int8.onnx", f"{models}/voices-v1.0.bin")
text = open(text_file).read()
samples, sr = k.create(text, voice=voice, speed=float(speed), lang="en-us")
sf.write(out, samples, sr)
print(out, round(len(samples)/sr,1), "s")
