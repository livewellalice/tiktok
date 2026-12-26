# tiktok

## Pramy Carnivore cat food clip

`pramy_tiktok_9x16.mp4` is the finished TikTok video (1080x1920, 55.8 s, Thai voice and captions).

| Path | What it is |
|---|---|
| `tl.py` | Scene times, voice placement, sound effects, captions |
| `render.py` | Draws every frame (graphics, lip sync, packs) |
| `audio.py` | Mixes voice, music and sound effects |
| `matte.py`, `mouth.py` | Cut out the cat, track its mouth |
| `bags.py`, `toon.py` | Cut out the packs, turn the tabby photo into a drawing |
| `asr.py`, `ts.py` | Speech recognition checks on the voice |
| `aud/`, `clip/`, `ref/`, `cut/` | Voice lines, animated cat scenes, reference photos, cut-outs |
| `fonts/` | Kanit (SIL Open Font License, see `fonts/OFL.txt`) |

### Rebuild

Needs ffmpeg and `pip install numpy scipy opencv-python-headless pillow soundfile onnxruntime`.
`matte.py` needs `isnet-general-use.onnx` from the rembg v0.0.0 GitHub release in `~/.u2net/`.
`toon.py` also needs `rembg`. `asr.py` and `ts.py` need `sherpa-onnx` and its
`sherpa-onnx-zipformer-thai-2024-06-20` model unpacked in `dl/th/`.

```sh
mkdir -p fr mt out
ffmpeg -i clip/s1hd.mp4 fr/a%04d.png
ffmpeg -i clip/s2hd.mp4 fr/b%04d.png
for k in 0 1 2 3; do python3 matte.py $k & done; wait
python3 mouth.py
python3 audio.py
for k in 0 1 2 3; do python3 render.py $k 4 & done; wait
for k in 0 1 2 3; do echo "file 'p$k.mp4'"; done > out/l.txt
ffmpeg -f concat -i out/l.txt -i out/mix.wav -c:v libx264 -crf 22 -maxrate 6M -bufsize 12M \
  -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 44100 -c:a aac -b:a 192k -shortest -movflags +faststart pramy_tiktok_9x16.mp4
```

After changing `tl.py`, only the last four steps are needed. Preview single frames with
`python3 render.py test 0.9 16 51` (writes `clip/test.jpg`).

## HEYTEA brown sugar boba "lab" clip

`heytea/heytea_lab_9x16.mp4` is the finished video (1080x1920, 18 s, Thai captions, original music, no voice).

```sh
python3 heytea/audio.py
ffmpeg -y -i heytea/mix_raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 44100 heytea/mix.wav
python3 heytea/render.py                       # full video
python3 heytea/render.py preview.jpg 0 3.2 10  # contact sheet of single frames
```
