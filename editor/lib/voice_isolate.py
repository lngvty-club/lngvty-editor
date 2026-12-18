"""AI voice isolation (DeepFilterNet 3, runs locally on the CPU): removes room noise, hum and echo
around a voice while keeping its natural tone. It was picked over filter-based clean-up, which
sounded muffled or processed (2026-10-26).

  python3 voice_isolate.py <in.wav> <out.wav>     (mono or stereo PCM in, mono 48 kHz PCM out)
"""
import sys
import wave
import warnings

import numpy as np

warnings.filterwarnings('ignore')


def read(path):
    w = wave.open(path)
    ch, sr, n = w.getnchannels(), w.getframerate(), w.getnframes()
    x = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768
    if ch > 1:
        x = x.reshape(-1, ch).mean(axis=1)
    return x, sr


def main():
    src, dst = sys.argv[1], sys.argv[2]
    import torch
    from df.enhance import enhance, init_df
    model, state, _ = init_df(log_level='ERROR')
    x, sr = read(src)
    if sr != state.sr():
        raise SystemExit(f'expected {state.sr()} Hz audio, got {sr}')
    out = enhance(model, state, torch.from_numpy(x).unsqueeze(0)).squeeze(0).numpy()
    o = wave.open(dst, 'wb')
    o.setnchannels(1)
    o.setsampwidth(2)
    o.setframerate(sr)
    o.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())
    o.close()


if __name__ == '__main__':
    main()
