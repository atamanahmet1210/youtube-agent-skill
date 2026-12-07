---
name: ig-carousel
description: >-
  Turn an idea, a thread, a blog post or a video into an Instagram carousel -
  slide-by-slide text, the cover slide, and the last slide that earns the
  save. Use for "carousel", "karusel", "kaydırmalı post", "slayt post",
  "turn this into slides".
---

# ig-carousel

A carousel is read, not watched, and it is saved, not liked. Its two jobs: **the cover stops the
scroll, and every slide makes the next swipe obvious.** The last slide is what gets it saved.

## Before you write

1. Read `~/.claude/instagram/voice.md`, or `~/.claude/youtube/voice.md` if that is the one that
   exists. If neither exists, ask for three of their own posts and write the voice file.
2. Write in the language the user posts in.
3. Never invent a number, a result or a source.

## The shape

- **Slide 1 - the cover.** One promise, 8 words maximum, readable at grid size. A number or a
  specific outcome beats any adjective. It must make sense without the caption.
- **Slide 2 - the why.** The problem or the stake in one or two lines. This is where people
  decide whether to keep swiping.
- **Slides 3 to N-1 - one point per slide.** Max ~25 words each. End slides on a half-step that
  pulls to the next one ("ama asıl fark şurada →"), not on a full stop every time.
- **Slide N - the save.** A summary or checklist worth keeping, then one ask.

**5-10 slides** is the default. Instagram allows 20; most ideas run out before 10. If a slide only
repeats the one before it, cut it.

## What to hand back

- every slide: the text on it, and one line of visual direction (layout, image, emphasis)
- two alternative covers, and which one you would pick
- the caption, written and linted with `/ig-caption`
- a word count per slide, flagging any over 25

## The gate

Nothing here publishes. This skill writes and you post. Every output ends in a block the user
copies, and the last line of every run is the question: **paylaşalım mı, değiştirelim mi?**
(ship it, or change it?)
