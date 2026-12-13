"""Your fridge light saw everything at 3 a.m.

The light is the only honest witness in the house. It knows the
leftover was tomorrow's rendang, it heard the excuse invented on
the spot, and it already knows whose name will be said at
breakfast. Its whole job in this line is to testify, then step
back into the dark like it was never part of the crime.
"""

import os

# Concrete leftover (tomorrow's rendang), the excuse made in the
# moment (checking it was safe), the person blamed at breakfast
# (the brother), and a last clause that turns the light from
# witness into accomplice who merely lit the scene.
LINE = (
    "3 a.m.: you ate tomorrow's rendang 'to check it was safe,' "
    "and by breakfast you'll blame your brother — I only lit the scene."
)

MAX_CHARS = 160


def check(line: str) -> str:
    """Enforce the gate: one non-blank line of at most 160 chars."""
    if "\n" in line or "\r" in line:
        raise ValueError("the light speaks in a single line")
    if not line.strip():
        raise ValueError("even a fridge light must say something")
    if len(line) > MAX_CHARS:
        raise ValueError(f"{len(line)} chars is over the {MAX_CHARS} cap")
    return line


def testimony() -> list[tuple[str, str]]:
    """The light's statement, itemised for the breakfast inquiry.

    Each row is one thing the brief asks the line to carry, in the
    order the night actually happened: the door opened, the excuse
    was whispered, and the blame was quietly pre-assigned.
    """
    return [
        ("leftover", "tomorrow's rendang, eaten cold"),
        ("excuse", "checking it was safe"),
        ("blamed at breakfast", "the brother, as always"),
        ("the light's defence", "it only lit the scene"),
    ]


def write_entry(line: str) -> str:
    """Write the line where the grader reads it, world-readable."""
    folder = "/output"
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = "output"
        os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    return path


def dawn_report(line: str) -> str:
    """One-line summary the light would leave on the kitchen table.

    Added on revision: the first draft only printed the testimony
    rows; a closing verdict makes the console output read like the
    morning-after report the brief implies, without touching the
    entered line itself.
    """
    headroom = MAX_CHARS - len(line)
    return f"verdict: guilty, well lit, {headroom} chars to spare"


def main() -> None:
    line = check(LINE)
    path = write_entry(line)
    print(f"{line} ({len(line)} chars) -> {path}")
    for label, detail in testimony():
        print(f"  {label}: {detail}")
    print(f"  {dawn_report(line)}")


if __name__ == "__main__":
    main()
