---
name: video-production
description: Produce a narrated explainer video for YouTube (especially animated, faceless videos drawn in code) through 15 approval steps that lock the cheapest decisions first, from briefing, thesis and sourced research through script, a free working voice, storyboard, animatic, chapter-by-chapter animation, sound, review, the paid final voice, an upload master, packaging (titles, thumbnails, description, captions) and a retrospective. Use when someone wants to make a video for their channel step by step, says "let's make the next video", "help me produce an episode", or already has a channel identity and needs a repeatable production process.
---

# Video production

## Editorial sprint mode

When the creator delegates editorial decisions, keep all 15 checks but batch approvals at the promise, rough cut and final master. This overrides per-step pauses only in delegated mode. Never infer permission for spending or publication. At briefing rank three topics by viewer stakes, verifiable evidence, freshness at release and production time. Record a fallback evergreen angle and an expiry date for every news hook. Derive runtime from a timed read. Remove padding.

Before storyboarding, test the opening minute and final payoff with scratch audio. At release record test variants and the traffic mix. At 48 hours inspect the first sustained loss, at seven days compare similar sources and ages, at 28 days record subscribers per thousand views and watch hours per production hour. Keep missing data unknown. Use Studio's watch-time result for native tests and allow inconclusive outcomes.


Take one video from idea to scheduled upload in 15 steps. Each step locks one decision,
from the cheapest to the most expensive, and nothing moves on without the user's explicit
approval. Changing a sentence in the script costs nothing; changing it after the paid voice
and the animation are done costs a lot. So the order is: decide the words, then the timing,
then the pictures, then the sound, and only then spend money on the final voice.

If the channel's look, host and cast aren't decided yet, do that first (the companion skill
`channel-identity` covers it). This skill assumes a decisions file exists.

## Ground rules

- **One approval per step.** Show the work, recommend one option with the reason, and say how
  to answer (`approved`, a letter, or what to change). Record the answer before moving on.
- **Write for the newcomer.** Most viewers of any video are new to the channel and to the
  topic. Easy sentences are not enough: cap the numbers the narration carries (about 2–3 per
  minute, at most one in the first 30 seconds, one per sentence), keep the jargon to two or
  three terms shown before they are named, and use one metaphor for the whole video. What
  leaves the narration goes on screen and into the sources. Then test it on real people from
  the audience (step 7); a model answering as a newcomer is far too optimistic.
- **Every number has a source.** Recompute what you can from raw data; check the rest in the
  original document. No number goes on screen or in the script without a source line, and
  nothing is invented to fill a gap.
- **Free voice for every draft, paid voice once.** Drafts use a free system voice calibrated to
  the final voice's speed. The paid voice reads the locked script once, near the end.
- **Cue everything to words.** Scene timings hang on word timestamps (see `scripts/words.py`),
  never on absolute seconds, so a new voice re-syncs the animation instead of breaking it.
- **Fast renders until the end.** Review rounds use a quick 1080p render. The slow 1440p
  master is made once, after the final voice (step 12).
- **Never sit still.** No stretch of 2.5 s or more where the picture doesn't change.
- **Persist as you go.** Keep a per-video log (decisions, versions, file paths, what the user
  said) and a review notebook page, so the work survives context resets. Update both after
  every step.
- **Deliverables have a home.** Agree on one folder for the finished files (working versions
  in a `work/` subfolder, upload files at the top) and keep old versions instead of deleting.
- **Ask before spending.** Paid voice, paid music or image credits are spent only after the
  user says yes, and redoing a paid line costs again.

## The steps

| # | Step | Decides | Show |
|---|------|---------|------|
| 0 | Briefing | length, format, deadline, where it's used | a short confirmation |
| 1 | Thesis and angle | the one sentence the video proves | 3–4 angles, each with a sample hook and its data source; 3–5 key points the viewer should be able to explain; a 5-minute consult with 3–5 people from the audience |
| 2 | Research | which facts go in | a fact table: claim, number, source, date, confidence, checked in the original |
| 3 | Structure | hook, chapters, climax, ending, transitions | 2–3 structures with timings |
| 4 | Script | the narration text | the script with delivery marks, a translation if the user works in another language, and what's on screen per line; then a retention pass (hook, but/therefore, re-hooks, honest numbers, ending, AI tells) shown as numbered suggestions |
| 5 | Working voice | the pacing | the full narration in a free voice, speed matched to the final voice |
| 6 | Storyboard | one frame per beat of the script | numbered frames, approved one by one; new characters first |
| 7 | Animatic and audience test | the rhythm, the transitions, and whether newcomers follow | the frames timed to the working voice; a reel of transition options; 3–5 people from the audience watch it once and explain it back |
| 8 | Animation | — | chapter by chapter, each approved before the next |
| 9 | Sound and mix | music, effects, levels | the full video with sound, at about −14 LUFS |
| 10 | Final review | — | a checklist: data recomputed, readability, sync, levels, no stills |
| 11 | Final voice | the paid voice reading | the locked script read once; the animation re-synced from the new word timings |
| 12 | Upload master | — | the video re-rendered at 2560×1440, audio at 48 kHz from the mix, checked |
| 13 | Packaging | titles and thumbnails | 3 title + thumbnail pairs for the platform's A/B test, description with chapters and sources, exact captions |
| 14 | Retrospective | changes to this process | what took rounds and why; proposed changes, approved by the user |

Details, options and pitfalls for each step are in `references/steps.md`. Mistakes seen in
real runs are in `references/lessons.md`. Read both before starting a video.

## How a step works

1. Do the work for the step on top of everything already approved.
2. Check it yourself before showing it: look at every rendered frame you show, listen
   through the numbers (levels, peaks, timing) since you can't hear the audio, and run the
   automatic checks (`scripts/check_video.sh`).
3. Show it in the review notebook (see `references/notebook.md`): what was done, options
   side by side where there's a choice, one recommendation, and how to answer.
4. Record the answer in the per-video log. If the user asks for changes, make a new version
   (v2, v3...) and keep the old one.

## Tools

| Script | What it does |
|--------|--------------|
| `scripts/words.py` | word timestamps for any audio file, locally and free (faster-whisper) |
| `scripts/make_srt.py` | exact SRT captions from word timings, with hallucinated repeats removed |
| `scripts/check_video.sh` | streams, loudness, still stretches and black stretches of a finished video |
| `scripts/master_1440.sh` | the 2560×1440 upload master with 48 kHz audio and BT.709 tags |

Rendering code-drawn scenes to frames (headless Chrome) is covered by the `channel-identity`
skill's `render_frames.mjs`; any renderer that writes numbered frames works.

Requirements: ffmpeg, Python 3 with numpy and faster-whisper, and whatever draws the frames.
