"""Write the character's one-line Yelp review of the player to /output/entry.txt."""
import os
import stat

LINE = (
    "One star. Eleven respawns, eleven sprints into the same spike pit. "
    "My corpse waves at me now. Even death is tired of this routine."
)


def main():
    assert 1 <= len(LINE) <= 199
    assert LINE.strip()
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(out, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
