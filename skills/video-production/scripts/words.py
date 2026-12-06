"""Word timings for a narration, locally and for free (faster-whisper), so the animation can be cued to words.

usage: python words.py <audio> <out.json> [--model small.en] [--lang en]
  <audio>     any file ffmpeg can read (mp3, wav, m4a, mp4...)
  <out.json>  [{"w": "word", "s": start_seconds, "e": end_seconds}, ...]

Needs: ffmpeg on PATH, `pip install faster-whisper numpy`.
The audio is decoded with ffmpeg to 16 kHz mono PCM first: faster-whisper's own decoder
fails on some MP3s.
Whisper sometimes "hears" a repeat of the last sentence in trailing silence; those words
come back with zero length (e <= s). make_srt.py drops them; cue animation on the words
you expect from the script, not on whatever the transcript adds.
"""
import argparse, json, subprocess
import numpy as np
from faster_whisper import WhisperModel

ap = argparse.ArgumentParser()
ap.add_argument('audio'); ap.add_argument('out')
ap.add_argument('--model', default='small.en'); ap.add_argument('--lang', default='en')
a = ap.parse_args()

pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', a.audio, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'],
                     capture_output=True, check=True).stdout
audio = np.frombuffer(pcm, dtype=np.int16).astype(np.float32) / 32768
model = WhisperModel(a.model, device='cpu', compute_type='int8')
segs, _ = model.transcribe(audio, word_timestamps=True, beam_size=5, language=a.lang)
words = [{'w': w.word.strip(), 's': round(w.start, 3), 'e': round(w.end, 3)} for s in segs for w in (s.words or [])]
json.dump(words, open(a.out, 'w', encoding='utf-8'), ensure_ascii=False)
print(len(words), 'words,', f'{len(audio) / 16000:.1f} s of audio')
