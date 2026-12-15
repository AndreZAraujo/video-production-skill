# Lessons from real runs

From producing the first videos of an animated explainer channel with this process.

## Process

- **Move the paid voice to the end.** In the first video the paid voice came early, and every
  script tweak after it cost credits. With the free working voice for all drafts, the second
  video's final voice was generated once with no retakes.
- **Calibrate the draft voice's speed.** The free voice was about 10% slower than the final
  one (9:29 against 8:34). Jokes timed on its long pauses needed 8 extra breaths later.
- **Absolute timings break.** Three scene timings written in seconds of the draft voice broke
  when the final voice arrived. Cue to words.
- **The first animated chapter is the expensive one** (4 versions); once the rigs and the
  scene kit existed, the last chapters were approved on the first try.
- **Don't skip the retrospective.** The first video was published without one, and its
  lessons were only written down a video later.
- **Keep the identity documents current.** Decisions made while producing (a redesigned
  character, new sound rules) belong in the channel's decisions file, not only in the
  video's log.

## Script

- **A script that reads well can still leak viewers.** A retention pass on a script the user
  was about to approve found 4 *and then* transitions out of 14, a promise of the video's
  payoff that arrived only at 1:50, and a chapter change with no bridge. All were one-line
  fixes once found.
- **Summary words hide data.** "All three times" described the last three of four cycles;
  the first one broke the pattern. "Almost nobody looks at this" had no source, and the point
  was in fact widely discussed. Check every *all*, *always*, *nobody* against the table.
- **Hook scoring scripts are word lists.** One popular hook scorer counts words like "you"
  and numbers; its own author notes it barely tells a creator's hits from their misses. Use
  such tools to look again, not as a grade, and never run downloaded code without reading it.

- **"Hard to follow" was the numbers, not the sentences.** Lay viewers (the creator's family)
  found the videos hard. The sentences were already easy (grade 4–5 readability); the load was
  about 36 data numbers per 1,000 words, against 5–15 for well-known explainer channels, plus
  everyday-sounding jargon and two metaphors on top of each other. Cutting numbers and terms,
  one metaphor, and testing with real newcomers were the changes.
- **The first cold open read like a table of contents.** It ended on three questions in a row
  ("where…, whether…, and what happens…") and opened on a chart the viewer may never have seen.
  Rewritten in the click → context → belief → twist → promise order, it mirrored the title in
  the first sentence and put one promise on screen instead of three in the ear.
- **A character's story can quietly mislead.** A panicked seller sold on the day before the
  worst day of all; the draft let viewers assume he lost that day. Saying that he looked smart
  on that day (and was still out when the rebound came) made the story honest and explained
  why panic selling feels right.
- **A number budget shortens scripts.** Written to 2–3 numbers per minute, a first draft came
  out at 10 of 15 minutes. Depth items planned per chapter (worked examples, side-by-side
  cases, scale comparisons) filled it with verified material, not padding.

## Storyboard

- **Small type and empty space stopped a review.** 35 frames looked fine on a monitor and had
  12–20 px text, labels on the chart lines and half-empty layouts; on an upright phone that text
  was 4–6 px. A type scale in real pixels and an automatic layout check (size floor, overlaps,
  text on data, largest empty rectangle) fixed all 35 in one pass. Check before showing, every
  time, because new content brings the problem back.

## Research and data

- **Recompute, then cross-check.** Re-downloading the price series at review time and
  re-running the calculations caught nothing wrong, which is the point: it's cheap insurance.
- **Some data sites need JavaScript** and return an empty page to scripts. Say so and use
  another independent source instead of skipping the check silently.
- **A famous statistic was out of date.** A figure widely quoted from a bank's guide came from
  an older edition; the current page no longer had it. Recomputing it on the video's own data
  gave a slightly different number, which is the one the video used.

## Sound

- **Synthesized effects were rejected** ("they hurt the ears"). Short real recordings, quiet
  and placed between lines, were approved at once.
- **Music that rises and drops out mid-sentence** was the first complaint. A steady, very low
  bed that never goes silent fixed it.
- **AI music in section-by-section mode** let a voice creep into an "instrumental". Original
  music synthesized in code avoided that and any licensing question.

## Video

- **Check for stills automatically.** A 3.6 s stretch with an empty panel slipped through
  manual review; freezedetect caught it.
- **A 1080p upload at CRF 18 is about 2 Mbps for flat animation.** That is fine quality, but the
  platform re-encodes it weakly. The 1440p master gets the better encode.

## Packaging

- **Thumbnail checkers are noisy.** Scores moved about 25 points on small changes, and the
  advice contradicted the image (asking for a split screen on a split screen). Two rounds,
  then trust the A/B test.
- **What scored, in two videos:** a sign/LED-board template was the best first draft both
  times; a chart-only template the worst both times. Scores rose with a big character whose
  face is lit by a spotlight, a dark clean background, numbers on solid labels in white, a
  split screen for comparisons, and a thick arrow or circle on the key element.
- **Title suggestions from tools** can contradict the video (an "it's fake" title for a video
  whose verdict was "not proven"). Check them against the conclusion.
- **Whisper invents repeats in silence.** Captions showed the last sentence twice; the
  repeated words had zero length. `make_srt.py` drops them.
- **Post on the audience's clock.** Midnight for the creator was late evening for the US
  audience; scheduling for the next afternoon gave the video its first hours in daytime.
