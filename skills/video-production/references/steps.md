# The 15 steps in detail

Each step lists what it locks, what to show, and the pitfalls seen in practice.

## 0. Briefing
- **Locks:** target length, format (long-form, short), deadline, anything time-sensitive.
- **Ask about dates.** If a fact will change soon (a central-bank decision, an earnings date),
  decide now whether to post before or after it. Posting before works if that line is written
  to hold either way ("on the ninth, the Fed decides…") and is updated later by a pinned comment.

## 1. Thesis and angle
- **Locks:** the one sentence the video proves, and the verdict it reaches.
- **Show:** 3–4 angles, each with a sample hook, the data that would back it and the risk.
- A verdict of "maybe, and here's how we'll know" is allowed and often more honest than a
  forced yes or no.
- **Write the yardstick:** 3–5 key points a viewer should be able to explain after watching,
  plus one transfer question ("a friend says X; what would you tell them?"). The audience test
  at step 7 grades the video against them.
- **Consult the audience now (5 minutes, 3–5 people).** Each myth the video might correct, as
  true/false with confidence from 1 to 5; "what do you think X means?" for each term you plan
  to use. Keep their exact words. Only correct a myth that at least 2 of 5 believe. The
  answers can arrive while steps 2–4 go on; mark where each myth would go.

## 2. Research
- **Locks:** the fact table. Every row: the claim, the number, the source, its date, and how
  confident you are.
- **Recompute what you can** from raw data (download the series, write the calculation, keep
  the script). Check quotes and statistics in the original document, not in an article about it.
- When a source can't be reached by your tools, say so instead of citing it from memory, or
  use an equivalent series from another provider and name it.
- **Check third-party figures on the primary page, current edition.** A statistic that
  "everyone quotes" can come from an older edition with a different window and be gone from
  the source today. When you can, recompute it on your own data and use your number.
- **Test rules fairly.** If the video tests a strategy (an exit rule, a timing method), give
  it its real conditions (cash earning interest, not 0%) and record the honest counter-number
  it wins on, so the verdict can say it.
- Mark anything illustrative (a made-up queue, a drawn volume bar) as illustrative in the log.

## 3. Structure
- **Locks:** hook, chapters with timings, climax, ending, and the transition between chapters.
- **Show:** 2–3 structures (a trial, an investigation, a countdown…). The first minute decides
  most of the retention: the hook states the stakes in the first sentences.
- **Size each chapter with its depth item.** A script that respects a number budget carries
  fewer facts per minute, so the length has to come from depth: a worked example, a character
  followed through real days, two cases side by side, a scale comparison, the longer history,
  the honest counter-number. Give every chapter a word budget and the item that fills it, and
  put the item in the fact table first. Without this, a first draft can come out a third short.
- For a long video, plan a partial answer near minute 3 and the strongest evidence at about
  60–70% of the runtime.

## 4. Script
- **Locks:** the narration, word for word.
- **Show:** the text with delivery marks (pauses, emphasis), what appears on screen for each
  line, and a translation if the user reviews in another language.
- Write numbers the way the voice should say them, and keep a plain-text copy for later diffs.
- **The cold open, in this order** (adapted from Paddy Galloway's intro sequence): the first
  sentence says the title's claim as an event; one sentence on why it matters to the viewer
  (by ~8 s); the belief the video tests, in the viewer's own voice (by ~15 s); the twist that
  confirms the thumbnail (by ~25 s); the promise, with its proof on screen, blurred if needed
  (by ~35 s). Then straight into the first story. No agenda list ("we'll look at A, B and C"),
  and don't open on an object a newcomer may never have seen.
- **Count the numbers the way the ear does.** Amounts, percentages, ratios, fractions and
  years count every time they are said; repeats count again. Say a period once and then
  "those years"; replace a second exact figure with a comparison ("almost as much"); keep the
  exact figure on screen. A first draft with 56 spoken numbers came down to 36 this way with
  no fact lost.
- **Characters are facts too.** When a character acts through real events (sells on a given
  day), trace what that action caused on every day shown and say it, even when it helps the
  other side of the argument.
- **Retention pass, before showing the script.** Run these checks and show what they found as
  numbered suggestions (current line, proposed line, which check, why), so the user can take
  some and not others:
  - **Hook.** The first sentence confirms what the title promises. Within about 45 seconds
    the viewer knows what the video will deliver (the test, the list, the answer), and a
    question is open that only the ending closes. No channel intro before that point.
  - **But / therefore.** Label every transition between beats and chapters as *but*,
    *therefore* or *and then* (Trey Parker and Matt Stone's rule). Rewrite the *and then*
    ones; that is where viewers leave. A chapter change with no bridge line is the worst case.
  - **Re-hooks.** Every chapter opens with a new reason to keep watching. Note the longest
    stretch without one (aim for no more than about 2 minutes in a long video). Strongest
    points go late, not first.
  - **Honest numbers.** Every summary word ("all", "always", "every time", "almost nobody")
    matches the data. Name the data points that break the pattern instead of counting only the
    ones that fit.
  - **Ending.** The opening question is answered in so many words, and the last lines point
    to a next video only if that video is really planned.
  - **AI tells.** Run a humanizer pass (not-X-but-Y contrasts, staged run-ups like "here's a
    small detail that says a lot", one-line closers). Keep the ones that are deliberate jokes
    or the thesis; cut repeats so the one that matters lands.
  - Report the new word count and runtime at the measured voice pace.

## 5. Working voice
- **Locks:** the pacing.
- Use a free system voice (Windows SAPI, macOS `say`, any local TTS) driven by SSML for pauses
  and emphasis.
- **Calibrate its speed to the final voice.** Measure the final voice's words per minute on a
  sample and set the free voice to match. If the draft voice is slower, jokes timed on its long
  pauses fall flat later and need extra breaths.

## 6. Storyboard
- **Locks:** one frame per beat, and any new character.
- New characters come first, as character sheets with 3–4 options each, at the same scale as
  the existing cast. Measure heights and keep a size table; never scale by eye.
- Frames are numbered by chapter (A1, A2…), so feedback can point at them.
- **Design for the phone, then measure.** Most views are on phones; an upright phone shows a
  16:9 frame at ~30 %. One idea per frame, big type, few words (about 25 at most), characters
  large, no half-empty layouts. On a 720-px-tall frame: text 28 px minimum, headlines 36+, the
  key number 56–110, the source line 18–19 and short enough to fit. Charts: 2–3 ticks, the
  annotation on its mark in a band the data never reaches, never on the line.
- **Before showing the frames, run the layout check** (`layout_check.mjs` + `layout_probe.js`
  in the companion channel-identity skill) and fix every failure: text under the floor, cut
  off, on top of data or of other text, or an empty area over 20 % of the safe area. Then look
  at a phone-width (390 px) sheet of the frames yourself.

## 7. Animatic and audience test
- **Locks:** the rhythm, the transitions, and whether newcomers can follow.
- Time the storyboard frames to the working voice's word timestamps.
- For transitions, render a reel of 10 or more options between real frames and let the user
  assign them by role: the default cut, the chapter change, the opening and ending, specials.
- **Audience test, before any money is spent on the final voice.** 3–5 people from the
  audience (not the team) watch the animatic once, on the device they normally use, without
  pausing and without a transcript. Then: explain the video back unaided; answer the key-point
  and transfer questions; the myth true/false again; and on a second viewing say "stop" at the
  first moment they felt lost or bored. A key point passes when 4 of 5 explain it correctly;
  rewrite any stretch two people flag. Never ask "was it clear?" (feeling clear and
  understanding are different things); ask "did you like it?" last and separately.

## 8. Animation
- **Show:** one chapter at a time. The first chapter usually takes the most rounds because the
  characters' rigs and the scene toolkit get built there; later chapters go faster.
- Every character gets eyes, blinks, a mouth and arm poses the first time it appears.
- Cue every move to a word. Keep a camera drift so nothing is ever fully still.
- Render in parallel processes and re-render only the scenes that changed.

## 9. Sound and mix
- **Locks:** the music bed, the chapter-change sound and the scene effects.
- **Music:** steady and low, about 17 dB under the voice, never silent, no ducking, swings of
  3 dB at most. Show options as 45-second excerpts of the real video with the voice on.
- **Effects:** real recordings only (CC0 or public domain, listed with their sources), short
  and quiet. Tie them to the scene's events: stamps, typing, handwriting, objects popping in.
- **Levels:** voice around −16 LUFS, the mix around −14 LUFS, peaks at −1 dBFS or lower.
  Run the limiter at 4× sample rate to catch inter-sample peaks.
- Show levels as "how loud" bars. A column of "dB below the voice" gets read backwards.

## 10. Final review
- Recompute every number from a fresh download and compare the data drawn in the scenes.
- Check that every scene with a number shows its source.
- Run `scripts/check_video.sh`: no still stretch of 2.5 s or more; black stretches only where
  intended; loudness on target.
- Watch the hook and every chapter change at phone size.
- Run the layout check again on the frames that changed since the storyboard.

## 11. Final voice
- Ask before spending. Generate the locked script once, chapter by chapter.
- Re-run `scripts/words.py` on the new voice and re-sync: scene timings follow the words.
- A faster voice squeezes jokes and reveals: add short breaths (0.3–0.75 s) only where the
  script already marks a pause, and check every joke frame by frame.
- Redo the mix with the same settings.

## 12. Upload master
- Re-render once at 2560×1440 (code-drawn scenes can just be drawn bigger, which is sharper
  than upscaling), or upscale the approved 1080p file if time is short.
- Audio at 48 kHz from the mix WAV, not from the compressed track. Tag BT.709.
- `scripts/master_1440.sh` does the encode; `scripts/check_video.sh` confirms it.
- Why: the platform gives 1440p uploads a better encode, which also improves what 1080p
  viewers see. The review renders stay fast because this happens only once.

## 13. Packaging
- **Titles:** 3, each attacking from a different angle (the contradiction, the format, the
  viewer's wallet). Keep the search term at the front. Check any tool-suggested title against
  the video's conclusion before using it.
- **Thumbnails:** 3 templates, one per title, for the A/B test (see lessons for what scored).
  Keep the top-right and bottom-right corners clear. Every number on a thumbnail is in the
  video and in the sources.
- A thumbnail-scoring tool is good for catching big problems; stop after two rounds or when its
  score stops rising.
- **Description:** hook, chapters taken from the chapter-card times, sources in the order they
  appear, a disclaimer where the topic needs one. Avoid `<` and `>` (YouTube rejects them).
- **Captions:** `scripts/make_srt.py` from the final voice's word timings, with a fix list for
  names the transcript gets wrong.
- **Upload:** schedule it for the audience's daytime, not whenever the file is ready. If the
  video went up privately at a lower quality, replace it before it goes public.

## 14. Retrospective
- Right after scheduling, while it's fresh.
- List each step's number of rounds and what caused them, then propose process changes as a
  list the user can approve or edit. Update this skill's references with the generic ones.
- **After about a week of views, read the audience retention.** Export the retention chart
  from the platform's analytics (YouTube Studio: the video, Analytics, Engagement, the
  audience-retention chart, download) and find three things: the loss in the first 30
  seconds, the cliffs (single steep drops, matched to the line being said with the word
  timings), and the steady slide across the middle. Turn each cliff into a step 4 check for
  the next script. Split the curve by new and returning viewers, and read rewatch spikes in an
  explainer as possible confusion, together with the drop that follows them. (Approach from the `yt-retention` skill in jakeschincariol/youtube-agent-skill.)
