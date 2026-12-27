"""Write down the words heard in a video or sound file, to compare with the script.

Free, and runs on the agent's own machine. Setup, once per session (about 640 MB):
  pip install sherpa-onnx numpy
  curl -L https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2 | tar xj

Use:
  python3 marketing/hear.py sherpa-onnx-whisper-small en film.mp4

It listens twice, the second time shifted by 5 seconds, because a word at the edge
of a 10-second piece can be misheard. It hears words only: not tone, not loudness,
not stray noises.
"""
import subprocess
import sys

import numpy as np
import sherpa_onnx

RATE, PIECE = 16000, 10

if len(sys.argv) != 4:
    sys.exit(__doc__)
model, language, film = sys.argv[1:]

raw = subprocess.run(
    ["ffmpeg", "-v", "error", "-i", film, "-ac", "1", "-ar", str(RATE), "-f", "f32le", "-"],
    check=True, capture_output=True).stdout
sound = np.frombuffer(raw, np.float32)
listener = sherpa_onnx.OfflineRecognizer.from_whisper(
    encoder=f"{model}/small-encoder.int8.onnx",
    decoder=f"{model}/small-decoder.int8.onnx",
    tokens=f"{model}/small-tokens.txt",
    language=language, task="transcribe", num_threads=2)

for start in (0, PIECE // 2):
    print(f"Listening from second {start}")
    for at in range(start * RATE, len(sound), PIECE * RATE):
        piece = listener.create_stream()
        piece.accept_waveform(RATE, sound[at:at + PIECE * RATE])
        listener.decode_stream(piece)
        print(f"  {at // RATE:4d}s  {piece.result.text.strip()}")
