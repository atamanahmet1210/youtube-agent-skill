---
name: ig-reel
description: >-
  Write an Instagram Reel from a raw idea - three hooks for the first two
  seconds, on-screen text, the shot list and the spoken script, sized to
  7-90 seconds. Use for "reel script", "reels fikri", "reel çekeceğim ne
  diyeyim", "write a reel", or an idea to turn into a vertical video.
---

# ig-reel

A Reel is decided in **the first two seconds, with the sound off**. Most people meet it muted in
the feed, so the opening frame and its on-screen text have to work without a word being heard.

## Before you write

1. Read `~/.claude/instagram/voice.md`, or `~/.claude/youtube/voice.md` if that is the one that
   exists. If neither exists, ask for **three of their own Reels** (or their captions), infer the
   voice and write `~/.claude/instagram/voice.md`. They have to say it out loud.
2. Write in the language the user posts in.
3. Never invent a number, a result or a source.

## The shape

1. **Frame one.** What is on screen at 0:00, before anything moves. Movement, a face mid-sentence,
   or the finished result. Never a logo, never a title card, never "hi guys".
2. **The hook (0-2 s):** one spoken line AND one on-screen line, with different words. Write THREE.
   For English hooks run them through `../yt-script/hookscore.py`; that tool's word lists are
   English, so for Turkish hooks judge the same five properties yourself - specific, about the
   viewer, a stake, an open question, under 12 words - and say which one is weakest.
3. **The body:** one idea per shot, 2-4 seconds per shot. Mark every beat
   `[EKRAN: ...]` / `[ON SCREEN: ...]` with what is seen and the text overlay.
4. **The payoff:** deliver what the hook promised, before the viewer has to wonder.
5. **The loop or the ask:** either the last line sets up the first (so a rewatch makes sense), or
   one ask - "kaydet", or a real question for the comments. Not both.

## Length

7-30 seconds by default. Go to 60-90 only if every shot earns it. Instagram allows up to 3
minutes, but length is a cost, not a feature. Estimate runtime at 150 spoken words per minute.

## What to hand back

- the three hooks, the one you would pick, and why
- the shot list with `[EKRAN]` text, spoken line and duration per beat
- the cover frame: which moment to use as the cover, and its 3-5 words of text for the grid
- the caption, written and linted with `/ig-caption`

## The gate

Nothing here publishes. This skill writes and you post. Every output ends in a block the user
copies, and the last line of every run is the question: **paylaşalım mı, değiştirelim mi?**
(ship it, or change it?)
