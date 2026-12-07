---
name: ig-caption
description: >-
  Write and lint an Instagram caption and its hashtags, checking the
  125-character fold, the 5-hashtag cap, engagement bait and competing asks.
  Use for "write my caption", "açıklama yaz", "hashtag", "caption for this
  post/reel/carousel", or a pasted caption to fix.
---

# ig-caption

The feed shows about **125 characters** before "... more". That first line is the caption; the rest
is for people who already stopped. Write the first line first, and write it last again.

```bash
python3 caption.py caption.txt
python3 caption.py --text "..."
```

## Before you write

1. Read `~/.claude/instagram/voice.md`, or `~/.claude/youtube/voice.md` if that is the one that
   exists. That is the user's voice: who they talk to, words they never use, what they will not
   claim. If neither exists, ask for **three of their own captions**, infer the voice and write
   `~/.claude/instagram/voice.md`.
2. Write in the language the user posts in. If they post in Turkish, the caption is Turkish; do not
   translate their tone into English marketing copy.
3. Never invent a number, a result or a source. Ask for it or write the line without it.

## The shape

1. **First line (under 125 characters):** the result, the number, or the tension. No greeting, no
   "yeni video", no hashtag, no bare emoji.
2. **The body:** short lines, one idea each. Say what is in the post that the image cannot say.
3. **One ask.** Save, comment with a real question, or the link in bio. One, not four. "Tag a
   friend" and "beğenmeyi unutma" are engagement bait; the tool flags them.
4. **Hashtags at the end, 3-5, never more than 5.** Instagram caps posts at 5 since December 2025.
   Use the topic's own words (#ultralight, #sırtçantası), not #keşfet, #reels, #viral.

## Write three, keep one

Write three captions with different first lines, run each through `caption.py`, and show the user
the best two with their scores and the specific issue on each. Fix what the tool flags before
handing over; if you leave a flag, say why.

## The gate

Nothing here publishes. This skill writes and you post. Every output ends in a block the user
copies, and the last line of every run is the question: **paylaşalım mı, değiştirelim mi?**
(ship it, or change it?)
