"""Exact captions (SRT) from word timings, one chapter file or several.

usage: python make_srt.py <out.srt> <words.json>[@offset] [<words.json>@offset ...] [--fix fixes.json]
  words.json  output of words.py ([{"w", "s", "e"}]); "@offset" = where that file starts in the
              final video, in seconds (e.g. ch2.json@51.41). Default 0.
  --fix       JSON list of [wrong, right] text replacements applied to every cue, for names the
              transcript gets wrong: [["Mclean", "McLean"], ["S &P", "S&P"]]

What it does:
  - drops whisper's hallucinated repeats: runs of 3+ zero-length words (and the word before the
    run when the run repeats the words just before it);
  - cues break on chapter changes, pauses over 0.7 s, sentence ends, or 74 characters;
  - cues over 42 characters are split into two lines at the space nearest the middle;
  - each cue stays 0.25 s after its last word, never overlapping the next.
Compare the result with your locked script before uploading: numbers come out as digits
(fine for captions), but names and homophones need the --fix list.
"""
import sys, json, re

args = sys.argv[1:]
fixes = []
if '--fix' in args:
    k = args.index('--fix'); fixes = json.load(open(args[k + 1], encoding='utf-8')); del args[k:k + 2]
out, inputs = args[0], args[1:]
if not inputs: sys.exit(__doc__)
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())

words = []
for ci, spec in enumerate(inputs):
    path, _, off = spec.partition('@'); off = float(off or 0)
    raw = json.load(open(path, encoding='utf-8'))
    z = [w['e'] <= w['s'] for w in raw]
    drop = {i for i in range(len(raw)) if z[i] and sum(z[max(0, i - 2):i + 3]) >= 3}
    for i in sorted(drop):
        if i - 1 >= 0 and i - 1 not in drop:
            j = i
            while j + 1 in drop: j += 1
            n = j - i + 2; rep = [norm(w['w']) for w in raw[i - 1:j + 1]]
            if i - 1 - n >= 0 and rep == [norm(w['w']) for w in raw[i - 1 - n:i - 1]]: drop.add(i - 1)
    for i, w in enumerate(raw):
        if i not in drop: words.append([w['w'], off + w['s'], off + w['e'], ci])
    if drop: print(f'{path}: dropped {len(drop)} hallucinated words')

cues, cur = [], []
def flush():
    if cur: cues.append(cur.copy()); cur.clear()
for w in words:
    if cur and (w[3] != cur[-1][3] or w[1] - cur[-1][2] > 0.7 or len(' '.join(x[0] for x in cur + [w])) > 74): flush()
    cur.append(w)
    if re.search(r'[.?!]$', w[0]) and len(' '.join(x[0] for x in cur)) > 28: flush()
flush()

def ts(t):
    t = max(0.0, t); ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f'{h:02d}:{m:02d}:{s:02d},{ms:03d}'
blocks = []
for k, c in enumerate(cues):
    txt = re.sub(r'\s+([,.?!%])', r'\1', ' '.join(x[0] for x in c))
    for a, b in fixes: txt = txt.replace(a, b)
    if len(txt) > 42:
        sp = [m.start() for m in re.finditer(' ', txt)]
        if sp: mid = min(sp, key=lambda p: abs(p - len(txt) / 2)); txt = txt[:mid] + '\n' + txt[mid + 1:]
    a, b = c[0][1], c[-1][2] + 0.25
    if k + 1 < len(cues): b = min(b, cues[k + 1][0][1] - 0.02)
    blocks.append(f'{k + 1}\n{ts(a)} --> {ts(b)}\n{txt}\n')
open(out, 'w', encoding='utf-8').write('\n'.join(blocks))
print(len(cues), 'cues; last ends', ts(cues[-1][-1][2]) if cues else '-')
