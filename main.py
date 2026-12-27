"""The small negotiation that happens before the feet touch the floor."""

# Built from the two halves of the lie: the promise, then the reality.
promise = "I tell myself I'll get up on the first alarm and make real breakfast"
reality = (
    "then I negotiate with the snooze button like it owes me money "
    "and eat a granola bar over the sink."
)

confession = f"{promise}, {reality}"

# One sentence only: a single closing period, nothing after it.
assert confession.endswith(".") and confession.count(".") == 1
assert len(confession) <= 240

print(confession)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as note:
        note.write(confession + "\n")
except OSError:
    pass  # Running locally without the contest output folder is fine.
