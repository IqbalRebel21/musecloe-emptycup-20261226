"""What an Empty Coffee Cup Would Text You at 3 PM.

One text message, at most 160 characters, from an empty desk mug at
3 PM begging its human for an afternoon refill. Clean everyday office
comedy, judged pairwise on: on-subject plea, a real laugh, the mug's
own voice, no wasted words, and clean recognisable humour.

Drafts written from different angles (first three ideas killed as the
ones every entrant writes: plain "refill me, I'm empty", running-on-
fumes / decaf threats, and "you keep checking me" with no second turn):

1.  It's 3 p.m. I've been empty since noon, and you've checked me
    four times like coffee might refill itself out of pity.
2.  Hi, it's your mug. Empty since noon. You've picked me up three
    times, sighed, and put me back -- like I'm the one who forgot.
3.  It's 3 p.m. and I'm still empty. You've checked twice since
    lunch; sadly, I do not refill out of optimism.
4.  Please refill me. I've sat empty since noon while you drank
    water in front of me like we're in an open relationship.
5.  It's 3 p.m. I'm empty, you're yawning at your screen, and
    somehow I'm the one being ignored. Refill us both.
6.  Refill me before 3:15 or I'm telling the plant you water it
    more faithfully than you feed me.
7.  I've been empty since noon and you've refilled your water
    bottle twice. I see where I rank, and it's below hydration.
8.  Refill me: it's 3 p.m., I'm empty, and you keep lifting me
    like hope weighs something. It doesn't. Coffee does.
9.  It's 3 p.m. and I'm no longer a mug, I'm a souvenir of your
    noon coffee. Refill the exhibit.
10. Empty since noon, lifted twice, refilled zero times. At 3 p.m.
    this stops being forgetfulness and starts being a management
    style.
11. 3 p.m. performance review: empty since noon, ignored through
    two meetings, still expected to motivate you. Refill me, manager.
12. I'm running on your optimism and a brown ring. It's 3 p.m.
    Refill me before I start tasting like a memory.
13. All that's left in me is a brown ring and your confidence.
    It's 3 p.m. One of those needs refilling.
14. We need to talk. It's 3 p.m., I've been empty since noon, and
    you're holding me like we're still fine.
15. You remembered the meeting, the deadline, and everyone's
    birthday. I'm empty at 3 p.m. Guess which one of us needs coffee.

Pairwise notes against the judge's criteria, in order:
- Draft 8 (hope weighs something) is the tightest and most poetic,
  but it earns a smile, not a laugh; the judge asks for a real
  punchline over a mild one, so it loses to a funnier line.
- Draft 9 (souvenir / exhibit) is a clever image, yet the punch is
  about the mug's status, not aimed at the human, and "exhibit"
  needs a half-second of decoding.
- Draft 12 (brown ring / memory) has the most mug-specific detail,
  but again lands poetic rather than funny, and the plea arrives
  late after two setup beats.
- Draft 10 (management style) has a personal sting, but the list
  opening reads like a report, not a text a tired coworker would
  be glad to receive.
- Draft 4 wins: the plea is explicit and first, the empty-since-
  noon status is the setup, and the second turn is a specific,
  embarrassing habit -- the human drinking water right in front of
  the empty mug. That betrayal reframes the mug as a jealous
  partner, and the strongest, most personal words are saved for
  the very end: "open relationship". It is clean, needs no niche
  reference, and stays funny on a re-read because the water detail
  keeps supporting the relationship reading.

Revision after testing draft 4 exactly as written (116 characters):
three specific flaws. First, it never says 3 p.m., and the judge's
first criterion is a mug texting at 3 PM -- the timestamp must be
in the message, not left to the bounty title. Second, "Please",
"I've sat" and "while" are wasted words in a contest that rewards
tightness. Third, plain "drank water" is past and distant; "just
drank" makes the betrayal happen seconds ago, in front of the mug,
which is what embarrasses the human. The final line therefore
front-loads the plea, states the time and the empty-since-noon
status in one clipped text-message fragment, keeps the water as
the second turn, and still ends on the personal punch. Nothing
after the punch explains it.
"""

import os

LINE = (
    "Refill me. It's 3 p.m., empty since noon, and you just drank "
    "water in front of me like we're in an open relationship."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
