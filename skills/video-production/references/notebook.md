# The review notebook

One web page per video, updated at every step, where the user reviews and answers. It
replaces long chat messages: the chat says what changed and links the page.

## Layout

- **Header:** the video's working title, the channel, and the date of the last update.
- **Step rail:** the 15 steps as small cards; done steps marked, the current one highlighted.
- **One section per step, newest at the bottom:**
  - a label with the step and the date;
  - what was done, in plain words;
  - the thing to review: a video player with a light web copy (480p is enough), images side
    by side for options, or a table;
  - a receipt block (`dt`/`dd`) with the facts: files, settings, sources, what was checked;
  - one recommendation when there is a choice.
- **Answer box at the end:** how to reply, with examples (`approved`, `B`, `3:07 longer pause`).
  Replace it at every step; never leave an old question on the page.
- **Footer:** a one-line history of the video (what was decided on which day).

## Practice

- Edit the page with a script that asserts each replacement happens exactly once, and keep a
  backup of the previous version.
- Put options side by side at the size they'll be seen (thumbnails at feed size too).
- Write numbers with their source; write durations as m:ss, levels in LUFS and dBFS, and loudness
  comparisons as bars.
- Keep a local copy of the page in the video's folder, with its images and web copies.
