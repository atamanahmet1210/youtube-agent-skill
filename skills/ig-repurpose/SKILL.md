---
name: ig-repurpose
description: >-
  Turn a YouTube video (or any long video, podcast or transcript) into
  Instagram Reels and a carousel, picking moments that stand on their own.
  Use for "YouTube videomu Reels'e çevir", "bu videodan reels çıkar",
  "repurpose for Instagram", or a transcript/video to cut for Instagram.
---

# ig-repurpose

A YouTube video already has the research, the takes and the footage. Instagram needs it in a
different shape: vertical, muted by default, and understandable with no video around it.

## Input

A transcript with timecodes (`.srt`/`.vtt`, YouTube's auto-captions are fine) or the video file.
If the user gives a video and no transcript, ask them to export the captions from YouTube Studio,
or transcribe it if a transcription tool is available. Never guess at what was said.

## Reels

Use the picking rules from `/yt-shorts` (`../yt-shorts/SKILL.md`): spans that open on a complete
thought, have a turn, and end on a line. Then adapt for Instagram:

- **15-60 seconds.** Shorter than a Short is usually better here.
- **A new first line AND a new first frame**, written with `/ig-reel`'s rules: it must work with
  the sound off.
- **On-screen text throughout**, because most viewers are muted. Note where captions go so they
  clear Instagram's UI (keep text out of the bottom ~20% and right edge).
- **Crop note:** what a 9:16 crop of the 16:9 frame loses - a screen, a second person, text - and
  whether to reframe, split-screen or zoom.

Show the top five candidates with timecodes and first line before writing any of them out, so the
user can reject one without reading the transcript.

## The carousel

One carousel per long video: the video's key steps or list as slides, written with `/ig-carousel`.
The last slide says the full video is on YouTube - "link in bio", not a URL, since caption links
do not click.

## What to hand back

- the ranked Reel candidates, then the chosen ones written out (hook, shots, `[EKRAN]` text,
  timecodes to cut)
- one carousel
- a caption for each, linted with `/ig-caption`
- a suggested posting order across the week (strongest Reel first)

## The gate

Nothing here publishes. This skill writes and you cut and post. The last line of every run is the
question: **paylaşalım mı, değiştirelim mi?** (ship it, or change it?)
