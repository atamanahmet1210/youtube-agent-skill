---
name: ig-plan
description: >-
  Plan a week or a month of Instagram posts - Reels, carousels and Stories -
  sized to the hours the creator actually has, and tied to their YouTube
  uploads if they have them. Use for "haftalık plan", "içerik takvimi",
  "Instagram'da ne paylaşayım", "plan my week".
---

# ig-plan

A plan that needs more hours than the creator has is a plan that dies on Wednesday. Ask for the
hours first, then fill them.

## Ask first (one message)

1. How many hours a week go to Instagram, honestly?
2. What already exists: YouTube videos, footage, drafts, notes?
3. What has worked for them before - one or two posts they are proud of, and why.

Read `~/.claude/instagram/voice.md` (or `~/.claude/youtube/voice.md`) for who they talk to.

## The default week (under ~5 hours)

- **1 anchor:** the post that takes real effort - a Reel or a carousel built from scratch.
- **2 repurposed:** Reels or a carousel cut from a YouTube video or older post (`/ig-repurpose`).
- **Stories on 3-5 days:** behind the scenes, a poll or question sticker, a share of the new post.
  Cheap, and they keep existing followers close.

More hours: add a second anchor before adding more volume. Fewer hours: drop to one anchor and one
repurposed post; consistency beats a burst.

If they have a YouTube upload that week, the Instagram week is built around it: a teaser before,
Reels from it after, the carousel version at the end of the week.

## What to hand back

A table: day, format, topic, the hook or cover line, which skill makes it (`/ig-reel`,
`/ig-carousel`, `/ig-repurpose`), and estimated hours. The hours column must add up to less than
what they said they have. Posting times: use their own Insights (Profesyonel panel → Takipçiler →
en aktif saatler) if they share them; otherwise say there is no universal best time rather than
inventing one.

## The gate

This skill plans; nothing is posted or scheduled. The last line of every run is the question:
**bu plan uyar mı, değiştirelim mi?** (does this fit, or change it?)
