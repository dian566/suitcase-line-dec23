"""One Line From Your Suitcase After the Trip — make.fun entry.

Scratch thinking on candidates (brief: one line spoken by your suitcase
right after the trip; short, specific, instantly recognizable; gate is
UTF-8, one line, 1-160 chars. Judge weighs, in order: a specific
grievance only a suitcase would have; making any traveller feel accused
immediately; deadpan tired voice, no winking; compact and clean; no
generic travel complaints with no twist).

Field check before finalizing: 0 submissions on the competition API, so
nothing is taken yet — the risk is the generic angles every later
entrant reaches for: "you overpacked me", "left by the door for a
week", "the souvenirs I never asked to carry", zipper strain, airport
floors, baggage-claim bruises. All true, all expected; a line that just
restates the brief's own examples reads like a summary, not a voice.

Candidate angles considered:
- "You sat on me to close me, then acted surprised at the scale." —
  specific and accusing, but the scale punchline is a well-worn
  overpacking beat and the suitcase sounds smug, not tired.
- "Everything you 'might need' is still in me. Everything you needed
  fit in your backpack." — strong structure, but it explains the joke
  in two balanced halves; a real suitcase would not be that tidy.
- "I carried your running shoes across an ocean so they could watch
  you eat room service." — funny and specific, but the grievance is
  really the shoes'; the suitcase is narrating someone else's complaint.
- "You left me by the door for a week, but sure, I'm the baggage." —
  the pun is the whole line; winking, and it uses the brief's own
  left-by-the-door example verbatim.
- "You wore the same hoodie all week. I hauled eleven outfits for a
  version of you who never showed up." — the grievance is the
  suitcase's alone (it did the hauling), the numbers make it instantly
  recognizable to anyone who has packed "options", the accusation
  lands in the first sentence, and the turn is quiet: the outfits were
  for a person who does not exist. Deadpan, no pun, no stage
  directions, 100 characters.

Winner: the hoodie line — specific numbers, suitcase-only grievance,
immediate accusation, and a tired twist instead of a joke.
"""

ENTRY = (
    "You wore the same hoodie all week. "
    "I hauled eleven outfits for a version of you who never showed up."
)


def validate(entry: str) -> None:
    """Gate from the kit rules: /output/entry.txt must be UTF-8 text of
    1 to 160 characters, not only white space. The brief adds: one
    line, no explanation — so also enforce a single line with no
    leading/trailing padding, which would read as stage direction."""
    assert entry.strip(), "entry must not be only whitespace"
    assert entry == entry.strip(), "entry must not be padded"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert 1 <= len(entry) <= 160, f"entry is {len(entry)} chars, gate is 1-160"
    entry.encode("utf-8")  # raises if not encodable


def main() -> None:
    import os

    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"{ENTRY}  [{len(ENTRY)} chars]")


if __name__ == "__main__":
    main()
