# YouTube studio — personal finance channel

Pipeline that turns a scene spec into a finished long-form video (1920x1080, 30fps), locally.

- `bin/scenes_v1.py` — video 1 spec: narration + visual per scene (source of truth; `script-draft.md` is an early draft).
- `bin/tts_all.py` — voices every scene with Kokoro (voice `am_michael`, speed 0.9) → `audio/sNN.wav` + `durs.json`.
- `bin/render.py` — draws motion graphics per scene → `video/sNN.mp4`.
- `bin/thumb1.py` — 1280x720 thumbnail. `bin/preview.py` — contact sheet.
- `scripts/voice.md` — channel voice profile.

## Rebuild in a fresh container

```bash
W=/path/to/work; mkdir -p $W/models
python3 -m venv $W/tts/venv && $W/tts/venv/bin/pip install kokoro-onnx soundfile
cd $W/models && for f in kokoro-v1.0.int8.onnx voices-v1.0.bin; do curl -sL -o $f https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f; done
$W/tts/venv/bin/python -I bin/tts_all.py $W/models bin/scenes_v1.py $W/build/v1/audio am_michael 0.9
python3 -I bin/render.py bin/scenes_v1.py $W/build/v1
```

Then concat `video/*.mp4` and `audio/*.wav` with ffmpeg and normalise audio (`loudnorm=I=-14:TP=-1.5:LRA=11`, AAC 192k).
