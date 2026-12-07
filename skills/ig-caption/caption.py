#!/usr/bin/env python3
"""caption.py - lint an Instagram caption before you post it.

    python3 caption.py caption.txt           # one caption per file
    python3 caption.py --text "..."          # a caption inline
    python3 caption.py caption.txt --json    # machine-readable

The caption's job is decided in its first ~125 characters: that is what the feed shows before
"... more". Everything after the cut only exists for people who already stopped scrolling, so this
checks the first line hardest. Works for Turkish and English captions.

Limits checked: 2,200 characters (Instagram's hard cap), 5 hashtags (Instagram's cap since
December 2025 - change MAX_TAGS if that moves again), 20 @mentions.
"""
import json, os, re, sys

HARD, FOLD, MAX_TAGS, MAX_MENTIONS = 2200, 125, 5, 20

TAG = re.compile(r"#[\wÀ-ɏ]+", re.UNICODE)
MENTION = re.compile(r"@[\w.]+", re.UNICODE)
NUM = re.compile(r"\d")
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿]")

# Tags so broad they put you in a feed with millions of posts and no audience of your own.
GENERIC = {"love", "instagood", "instagram", "photooftheday", "reels", "reel", "viral", "explore",
           "explorepage", "fyp", "foryou", "trending", "like4like", "follow4follow", "keşfet",
           "kesfet", "keşfetbeniöneçıkar", "kesfetbenionecikar", "keşfetteyiz", "beğen", "takip",
           "takipleşelim", "instadaily", "reelsinstagram", "trend"}

# Engagement bait: asks for an action instead of earning it. Meta demotes it on its surfaces.
BAIT = re.compile(r"(tag a friend|like if|comment yes|share if|double tap|"
                  r"arkadaşını etiketle|beğen(meyi)? unutma|beğenirsen|yorumlara evet|kaydet ve paylaş)", re.I)

CTA = re.compile(r"(?<!\w)(link (in|in my) bio|linki? (bio|profil)\w*|save this|kaydet(in)?(?!\w)|"
                 r"yorum(a|lara)? yaz(ın)?(?!\w)|comment(?!\w)|dm me|dm at(?!\w)|share(?!\w)|"
                 r"paylaş(ın)?(?!\w)|takip et(in)?(?!\w)|follow(?!\w))", re.I)

VAGUE = {"amazing", "incredible", "insane", "crazy", "ultimate", "best", "secret", "epic",
         "inanılmaz", "muhteşem", "efsane", "çılgın", "harika", "mükemmel", "sır", "en iyi"}

FILLER_OPEN = re.compile(r"^(hey|hi|hello|merhaba|selam|herkese|bugün|today|new post|yeni (video|post|reels?))\b", re.I)


def first_line(t):
    for line in t.splitlines():
        if line.strip():
            return line.strip()
    return ""


def check(text):
    t = text.strip()
    n = len(t)
    issues, good = [], []
    tags = TAG.findall(t)
    mentions = MENTION.findall(t)
    head = t[:FOLD]
    line1 = first_line(t)

    if n > HARD:
        issues.append(("length", f"{n} characters - Instagram's hard cap is {HARD}"))
    else:
        good.append(f"{n} characters, inside the {HARD} cap")

    # the fold
    if not line1:
        issues.append(("empty", "no caption"))
    else:
        if line1.startswith("#") or (EMOJI.match(line1) and len(EMOJI.sub("", line1).strip()) < 3):
            issues.append(("first-line", "opens on a hashtag or bare emoji - the fold is wasted"))
        if FILLER_OPEN.match(line1):
            issues.append(("first-line", f'opens on a greeting ("{line1[:30]}") - lead with the point'))
        if len(line1) > FOLD:
            cut = head.rsplit(" ", 1)[0]
            issues.append(("fold", f'the first line runs past the fold; the feed shows "{cut}..."'))
        else:
            good.append(f"first line is {len(line1)} characters, fully visible before \"more\"")
        if NUM.search(line1):
            good.append("first line carries a concrete number")
        v = sorted({w for w in VAGUE if re.search(r"(?<!\w)" + re.escape(w) + r"(?!\w)", line1.lower())})
        if v:
            issues.append(("vague", f"{', '.join(v)} in the first line - swap for a number, a name or a result"))

    # hashtags
    if len(tags) > MAX_TAGS:
        issues.append(("hashtags", f"{len(tags)} hashtags - Instagram allows {MAX_TAGS}; the post may fail or the extras get dropped"))
    elif tags:
        good.append(f"{len(tags)} hashtag(s), inside the {MAX_TAGS} cap")
    gen = sorted({x[1:] for x in tags if x[1:].lower() in GENERIC})
    if gen:
        issues.append(("generic-tags", f"#{', #'.join(gen)} - too broad to reach anyone; use the topic's own words"))
    if any(x in head for x in tags):
        issues.append(("tags-in-fold", "hashtags inside the first 125 characters spend the fold on tags"))
    dup = sorted({x.lower() for x in tags if [y.lower() for y in tags].count(x.lower()) > 1})
    if dup:
        issues.append(("duplicate-tags", f"repeated: {', '.join(dup)}"))

    if len(mentions) > MAX_MENTIONS:
        issues.append(("mentions", f"{len(mentions)} @mentions - Instagram allows {MAX_MENTIONS}"))

    # asks
    if BAIT.search(t):
        issues.append(("bait", f'engagement bait ("{BAIT.search(t).group(0)}") - ask a real question instead'))
    ctas = {m.group(0).lower() for m in CTA.finditer(t)}
    if len(ctas) > 2:
        issues.append(("too-many-asks", f"{len(ctas)} different asks ({', '.join(sorted(ctas))}) - pick one"))
    elif ctas:
        good.append(f"one clear ask ({', '.join(sorted(ctas))})")
    else:
        issues.append(("no-ask", "no ask at all - save, comment, or link: choose one"))

    score = max(0, min(100, 100 - 13 * len(issues) + 3 * len(good)))
    return {"chars": n, "first_line": line1, "hashtags": tags, "score": score,
            "issues": issues, "good": good}


def show(r):
    print(f'\n  first line: "{r["first_line"][:80]}"')
    print(f"  {r['chars']} chars   {len(r['hashtags'])} hashtags   score {r['score']}/100")
    for k, m in r["issues"]:
        print(f"    x  {k:<15} {m}")
    for m in r["good"]:
        print(f"    ok                 {m}")
    print()


def main():
    a = sys.argv[1:]
    as_json = "--json" in a
    a = [x for x in a if x != "--json"]
    if "--text" in a:
        text = a[a.index("--text") + 1]
    elif a and os.path.exists(a[0]):
        text = open(a[0], encoding="utf-8").read()
    else:
        print(__doc__)
        sys.exit(1)
    r = check(text)
    if as_json:
        print(json.dumps(r, indent=1, ensure_ascii=False))
    else:
        show(r)


if __name__ == "__main__":
    main()
