#!/usr/bin/env python3
"""Sommelier -- a text from an empty coffee mug at 3 PM.

Final rewrite. The round-2 line ("3pm. empty since noon. at 12:40
you put three pens in me. THREE. refill me, pen-pusher.", 87
characters) placed 207/1608 at 57.55% with only 5 paid places, so
this version is built from zero against the judge's brief, in
order: (1) a text from an empty mug at 3 PM begging for a refill,
(2) a real laugh with a punchline, (3) the mug's own voice,
(4) no wasted words inside 160 characters, (5) clean everyday
humour. The round-2 flaws, specifically: the pen-pusher pun is
predictable the moment the pens appear, "THREE." repeats a fact
instead of raising the stakes, the timestamps list the premise
expositionally, nothing public or irreversible hangs on the plea,
and the demoted-to-pen-holder trope is the first idea a thousand
entrants write. A sharper final needs a new angle, not a polish
of that pun.

Pool, drafted from different angles (first three ideas killed as
familiar: cheating paper cup, pen holder, decaf blackmail):

- "hello?? 3pm. empty since noon. you've lifted me six times and
  sipped air. refill me before seven, mime." -- phantom-sip is
  instantly recognisable and the count escalates, but picking up
  an empty mug is a first-idea cluster many entrants will write.
- "hello?? 3pm. empty since noon, demoted to candy jar, and I
  rattle every time you lie in meetings. refill me, smuggler."
  -- coherent demotion plus audible stakes, but hiding candy is
  less universal than coffee desperation and the mug's own
  emptiness does less work.
- "3pm. empty since noon. refill me, or HR learns who actually
  wrote your morning report." -- authority lever, generic
  blackmailer voice, last word is not a personal hit.
- "3pm. empty since noon. you turn my chip to the wall like I'm
  embarrassing you. refill me, coward." -- the chip is truly
  mug-specific, but the laugh is gentle pathos, not a punchline.
- "3pm. empty since noon. you left me in the meeting room and
  Greg is holding my handle. refill me, abandoner." -- the
  handle makes it intimate, the jealous-partner frame is familiar.
- "3pm. empty since noon. a paper cup is sitting on my rim like
  a hat. refill me, cheater." -- visual humiliation, cheating
  frame again, and the plea has no consequence behind it.
- "3pm. empty since noon, propping the supply door open. refill
  me before someone kicks me, doorman." -- real demotion and a
  kick for stakes, but a mug as doorstop strains coherence.
- Winner below: the owner, instead of refilling or even washing
  the mug abandoned by the sink, performs a wine tasting on its
  last cold drop -- sniffed, swirled, nodded -- and the last
  word reframes that whole pantomime in one personal insult.
  The setup never says "wine", so "sommelier." resolves the
  three actions retroactively; re-reading makes it funnier, not
  flatter. "hello??" is authentic double-text desperation from a
  mug that has stopped being polite, the sink is the demotion,
  and the plea is explicit before the punch lands last.

Pairwise against round 2 on the judge's criteria: both beg
explicitly at 3pm (tie on 1); the sommelier pantomime is a
visual laugh with a retroactive reframe, where pen-pusher is a
pun telegraphed by its own setup (win on 2); the double-text
opener and sink abandonment are a specific mug with a history,
not a narrator listing timestamps (win on 3); round 2 is
shorter, but every fragment here is a separate beat -- double
text, time, empty since noon, abandonment, three-action
pantomime, plea, punch -- with no repeated fact (near tie on 4,
decided by 2 and 3); both are clean everyday office humour
(tie on 5). Clearly better overall.

Polish variants, tested after the pairwise round:
- Dropping "hello??" (113) is tighter but loses the double-text
  voice that makes it a text message rather than a caption.
- Dropping "left by the sink" (103) loses the abandonment turn:
  the owner picked the mug up, tasted its dregs, and still did
  not refill or wash it -- that neglect is the wince.
- Adding "like wine" before the plea telegraphs the last word
  and turns a retroactive reframe into an explained simile.
- "nodded at your boss" adds a public stake but lengthens the
  pantomime and blurs whose approval the nod was; the three
  bare verbs in a row are the funnier rhythm.
- "sir, you sniffed..." adds passive-aggression the double
  text already carries; one voice marker is enough.
At 121 characters the line stays a sharp short text, well
inside the 160 gate, and removing any fragment breaks a beat:
double text, 3pm, empty since noon, abandonment, sniff, swirl,
nod, plea, punch. Re-read three times it holds: the nod is
funnier once you know he was approving a cold drop.

Output gate: the judge reads entry.txt under $MAKEFUN_OUTPUT_DIR
when that variable is set, with /output/entry.txt as the kit's
fallback path; write both locations when they differ so neither
reader finds a stale or missing file. The environment path is
primary and must succeed; the fallback is best-effort when a
primary path exists, so an unwritable /output cannot fail an
entry the judge can already read, and mandatory when it is the
only path. Deterministic: one fixed string, no randomness, no
clock, no network; two runs are byte-identical.
"""

import os

ENTRY = (
    "hello?? 3pm. empty since noon, left by the sink. you sniffed "
    "my last cold drop, swirled it, nodded. refill me, sommelier."
)


def output_paths() -> list[str]:
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        paths.append(os.path.join(env_dir, "entry.txt"))
    fallback = "/output/entry.txt"
    if fallback not in paths:
        paths.append(fallback)
    return paths


def write_entry(path: str) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert len(ENTRY) == 121, len(ENTRY)  # regression lock, see docstring
    assert ENTRY.strip() == ENTRY and ENTRY
    paths = output_paths()
    write_entry(paths[0])  # primary path must succeed
    for path in paths[1:]:
        try:
            write_entry(path)  # fallback copy, best-effort
        except OSError:
            pass


if __name__ == "__main__":
    main()
