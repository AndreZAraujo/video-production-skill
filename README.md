# Video Production: a Claude skill

*[Leia em português](README.pt-BR.md)*

A [Claude Code](https://claude.com/claude-code) skill for producing a narrated explainer
video for YouTube **one approved step at a time**, from the idea to a scheduled upload.

The order puts the cheapest decisions first. The thesis, the facts and the script are
locked before anything is drawn; every draft uses a free voice; the paid voice reads the
final script once; and the slow high-quality render happens once, at the end. Each step
ends with your explicit approval, recorded in a per-video log and a review page.

It was built while producing the first videos of an animated, faceless finance channel
drawn in code, so it leans towards that kind of video. The steps work for any narrated
explainer. For the channel's look, host and cast, see the companion skill
[channel-identity](https://github.com/AndreZAraujo/channel-identity-skill).

## The process

| # | Step | You review |
|---|------|------------|
| 0 | Briefing | length, format, deadline |
| 1 | Thesis and angle | 3–4 angles with a sample hook and their data; the key points; a short consult with people from the audience |
| 2 | Research | a fact table, every number with its source |
| 3 | Structure | 2–3 chapter plans with timings |
| 4 | Script | the narration, with what's on screen per line, and a retention pass as numbered suggestions |
| 5 | Working voice | the full narration in a free voice |
| 6 | Storyboard | numbered frames and any new character |
| 7 | Animatic and audience test | the frames timed to the voice; transition options; 3–5 newcomers watch it and explain it back |
| 8 | Animation | one chapter at a time |
| 9 | Sound and mix | the video with music and effects, about −14 LUFS |
| 10 | Final review | data recomputed, readability, sync, no still stretches |
| 11 | Final voice | the paid voice, once, with the animation re-synced |
| 12 | Upload master | the 2560×1440 file with 48 kHz audio |
| 13 | Packaging | 3 title + thumbnail pairs for A/B testing, description, captions |
| 14 | Retrospective | what took rounds, and changes to the process |

## Install

**As a plugin (Claude Code):**

```
/plugin marketplace add AndreZAraujo/video-production-skill
/plugin install video-production@video-production
```

**Manually:** copy `skills/video-production/` into `~/.claude/skills/` (or into
`.claude/skills/` inside a project).

Then ask something like *"let's make the next video for my channel"*.

### Requirements

- ffmpeg
- Python 3 with numpy and `faster-whisper` (word timings and captions, run locally)
- Something that draws your frames (the channel-identity skill has a headless Chrome renderer)

## What's inside

```
skills/video-production/
  SKILL.md                  the process Claude follows
  references/steps.md       each step: what it locks, what to show, pitfalls
  references/lessons.md     mistakes and findings from real runs
  references/notebook.md    how the review page is organised
  scripts/words.py          word timestamps for any audio file (faster-whisper, local, free)
  scripts/make_srt.py       exact SRT captions from word timings, hallucinated repeats removed
  scripts/check_video.sh    streams, loudness, still stretches and black stretches
  scripts/master_1440.sh    the 2560x1440 upload master with 48 kHz audio and BT.709 tags
```

### Try the tools directly

```bash
cd skills/video-production
python scripts/words.py narration.mp3 words.json
python scripts/make_srt.py captions.srt ch1.json@0 ch2.json@51.4 --fix fixes.json
bash scripts/check_video.sh final.mp4
bash scripts/master_1440.sh final.mp4 mix.wav upload.mp4
```

## Notes

- **Sources, not vibes.** Every number on screen or in the script has a source line, and the
  numbers that can be recomputed from raw data are recomputed at review time.
- **Ask before spending.** Paid voice and paid music credits are spent only after you agree.
- **Sound effects from real recordings** (CC0 or public domain, with a sources list) went over
  much better than synthesized ones.

## License

MIT. See [LICENSE](LICENSE).
