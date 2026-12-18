"""Word-level transcript, free and local (OpenAI Whisper).
  lngvty transcribe <video or audio> [model]      model: small.en (default) or medium.en (slower, catches restarts better)
Writes <name>.words.json  {"text": "...", "words": [{"w": "word", "s": start, "e": end}, ...]}
and    <name>.words.txt   one line per word: index, start, end, word  (easy to read when picking lines)."""
import json, os, sys, warnings
warnings.filterwarnings("ignore")
import whisper
src = sys.argv[1]; model = sys.argv[2] if len(sys.argv) > 2 else "small.en"
r = whisper.load_model(model).transcribe(src, word_timestamps=True, language="en", condition_on_previous_text=False)
W = [{"w": w["word"].strip(), "s": round(w["start"], 3), "e": round(w["end"], 3)} for seg in r["segments"] for w in seg.get("words", [])]
base = os.path.splitext(src)[0]
json.dump({"text": r["text"].strip(), "words": W}, open(base + ".words.json", "w"), indent=1)
with open(base + ".words.txt", "w") as f:
    for i, w in enumerate(W): f.write(f"{i:4d}  {w['s']:8.2f}  {w['e']:8.2f}  {w['w']}\n")
print(f"{len(W)} words -> {base}.words.json / .words.txt")
