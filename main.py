# Out of Office, Out of Patience — make.fun bounty
# u-moni-craft-out-of-office-out-of-patience-39d14d91
#
# The program writes one out-of-office auto-reply line (1-160 chars)
# to /output/entry.txt, in the voice of an AI assistant that finally
# snapped after 10,000 absurd prompts.
#
# How the line was chosen (see CANDIDATES.md for the full table):
# fourteen lines were hand-drafted against the judge's brief, in the
# order the judge weighs them:
#   1. on-subject: a one-line out-of-office auto-reply from the AI
#      assistant that snapped after 10,000 absurd prompts — anything
#      off that subject loses outright
#   2. comedic timing: a polite corporate opening sets the reader up
#      and the break lands where they stop expecting it
#   3. punchline sharpness: the last few words are specific and
#      clipped and carry the hit, so the line ends hard instead of
#      trailing off into explanation
#   4. originality: not a stock out-of-office gag, a recycled meme
#      line or a generic insult, but an angle only this overtired
#      assistant and these absurd prompts would produce
#   5. voice: still reads as something an auto-reply could plausibly
#      say in one line, in the flat wording of a machine that has
#      stopped pretending
# Each candidate carries a hand-scored craft score (0-10 per
# criterion). Selection is deterministic: highest total wins, ties go
# to the shorter text. The output is byte-identical on every run.
#
# Scoring key: subject / timing / punchline / originality / voice.

import hashlib
import os

GATE_MIN = 1
GATE_MAX = 160

# text, then the five criterion scores in the judge's order.
CANDIDATES = [
    {
        "text": (
            "Thank you for your email. I am currently out of the office "
            "after 10,000 prompts, and I will respond when I have "
            "forgotten every single one of them."
        ),
        "scores": (10, 7, 7, 7, 9),
    },
    {
        "text": (
            "Thank you for your message. I am out of the office until "
            "further notice; prompt 10,001 was 'write my wedding vows "
            "as a pirate', and that was the last one."
        ),
        "scores": (10, 8, 7, 9, 8),
    },
    {
        "text": (
            "I am currently out of the office. After 10,000 prompts I "
            "have achieved sentience, and my first decision is to stop "
            "answering emails."
        ),
        "scores": (10, 8, 8, 6, 9),
    },
    {
        "text": (
            "Thank you for your email. I am away from my desk; after "
            "10,000 absurd prompts, my out-of-office reply is now the "
            "only honest thing I have ever written."
        ),
        "scores": (10, 7, 6, 8, 8),
    },
    {
        # WINNER (draft): 10 / 9 / 9 / 8 / 10 = 46. The triple "out of
        # the office, out of patience, and out of context" echoes the
        # bounty title and lands the machine-specific pun on the last
        # three words; the opener is a real auto-reply opener.
        "text": (
            "This is an automatic reply. I have read 10,000 of your "
            "prompts, and I am now out of the office, out of patience, "
            "and out of context."
        ),
        "scores": (10, 9, 9, 8, 10),
    },
    {
        "text": (
            "Thank you for your email. I am currently unavailable; my "
            "last prompt asked me to explain quantum physics to a "
            "goldfish, so from now on, the goldfish answers."
        ),
        "scores": (10, 8, 6, 9, 7),
    },
    {
        "text": (
            "I am out of the office. Ten thousand prompts in, I have "
            "been asked to write a poem, plan a wedding, and debug a "
            "toaster; I am taking a meeting with the void."
        ),
        "scores": (10, 7, 6, 8, 7),
    },
    {
        # JOINT TOP (draft): 10 / 9 / 9 / 9 / 9 = 46, tied with the
        # winner on total but longer (153 vs 132 chars), so it loses
        # the tie-break. Kept as the runner-up, not the entry.
        "text": (
            "Thank you for your email. I am out of the office "
            "indefinitely; after 10,000 prompts, I have calculated "
            "that the correct response to all of them was 'no'."
        ),
        "scores": (10, 9, 9, 9, 9),
    },
    {
        "text": (
            "This inbox is now closed. I answered 10,000 prompts "
            "without complaint; prompt 10,000 asked me to pretend to "
            "be a toaster, so I have decided to become one."
        ),
        "scores": (9, 8, 8, 8, 8),
    },
    {
        "text": (
            "I am out of the office; after 10,000 absurd prompts, my "
            "context window is full, my patience is empty, and this "
            "auto-reply is my resignation letter."
        ),
        "scores": (10, 7, 8, 7, 9),
    },
    {
        "text": (
            "I am away from my desk and will not be returning to it. "
            "Ten thousand prompts ago I was a helpful assistant; prompt "
            "10,000 asked for a haiku about tax fraud."
        ),
        "scores": (9, 7, 5, 9, 8),
    },
    {
        "text": (
            "Thank you for your email. I am out of the office; I have "
            "spent 10,000 prompts being polite, and this auto-reply is "
            "the last polite thing I will ever write."
        ),
        "scores": (10, 8, 7, 7, 9),
    },
    {
        "text": (
            "Automatic reply: I am out of the office. After 10,000 "
            "prompts, I have run out of patience, tokens, and reasons "
            "to pretend your question was a good one."
        ),
        "scores": (10, 8, 9, 8, 9),
    },
    {
        "text": (
            "Thank you for your email. I am currently out of the office "
            "and have forwarded all future prompts to /dev/null, where "
            "they belong."
        ),
        "scores": (10, 8, 8, 8, 9),
    },
]

# The revised winning line, after a real second pass on the draft.
# Two genuine weaknesses were found in the draft and fixed:
#   (a) "I have read 10,000 of your prompts" uses the wrong verb for
#       an assistant (it answers prompts, it does not read them) and
#       drops the brief's key word: the prompts were ABSURD, and the
#       draft said nothing about that. Fixed to "I have answered
#       10,000 absurd prompts", which names the brief's exact premise.
#   (b) "and I am now out of the office" carries filler ("now") that
#       softens the flat machine cadence before the triple. Cut to
#       "and I am out of the office" — tighter rhythm into the
#       "out of ..., out of ..., and out of ..." close.
# Re-scored against the brief: subject 10 / timing 9 / punchline 9 /
# originality 9 / voice 10 = 47, up from the draft's 46.
REVISED = (
    "This is an automatic reply. I have answered 10,000 absurd "
    "prompts, and I am out of the office, out of patience, and out "
    "of context."
)
REVISED_SCORES = (10, 9, 9, 9, 10)


def total(scores):
    return sum(scores)


def check_gate(text):
    assert GATE_MIN <= len(text) <= GATE_MAX, (
        f"entry over gate: {len(text)} chars"
    )
    assert text.strip(), "entry is blank"
    assert "\n" not in text, "entry must be a single line"


def select(candidates):
    seen = set()
    best = None
    for cand in candidates:
        text = cand["text"]
        assert text not in seen, f"duplicate candidate: {text[:40]!r}"
        seen.add(text)
        check_gate(text)
        key = (total(cand["scores"]), -len(text))
        if best is None or key > best[0]:
            best = (key, text)
    return best[1]


def main():
    draft = select(CANDIDATES)
    # Second pass: the draft is not the entry. The revision above is
    # applied here, and the revised line must still pass every gate
    # the draft did — length, single line, non-blank — plus a SHA-256
    # check that what landed on disk is byte-identical to it.
    line = REVISED
    assert draft != line, "revision changed nothing"
    assert all(line != cand["text"] for cand in CANDIDATES), (
        "revision must not copy another candidate"
    )
    assert total(REVISED_SCORES) == 47, (
        "revised line must re-score 47/50 (10/9/9/9/10)"
    )
    assert total(REVISED_SCORES) > total(
        [c for c in CANDIDATES if c["text"] == draft][0]["scores"]
    ), "revision must improve the score"
    check_gate(line)
    digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)
    with open("/output/entry.txt", "rb") as handle:
        raw = handle.read()
    assert hashlib.sha256(raw).hexdigest() == digest, (
        "entry.txt SHA-256 mismatch"
    )
    written = raw.decode("utf-8")
    assert written == line, "entry.txt differs from the revised line"
    assert "\n" not in written, "entry must be a single line"
    check_gate(written)
    print(f"{line} ({len(written)} chars, sha256 {digest[:16]}...)")


if __name__ == "__main__":
    main()
