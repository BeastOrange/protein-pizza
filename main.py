"""Entry generator for the 1 kg high-protein pizza bounty on make.fun.

Outputs a validated single-paragraph pitch to /output/entry.txt or a temp dir.
"""

from pathlib import Path
import tempfile

PITCH = (
    "One kilo of pizza, 120 grams of protein. Start with a crust of 300g Greek "
    "yoghurt and 250g self-raising flour: soft, chewy, no yeast wait. Spread "
    "150g tomato passata, then 200g part-skim mozzarella and 100g shredded "
    "chicken breast, with torn basil and a drizzle of olive oil. Bake 15 "
    "minutes at 220°C in your home oven until the edges blister and the "
    "cheese bubbles. Every slice is a pizza — crisp base, rich sauce, "
    "stretchy cheese — built from ordinary supermarket ingredients, no protein "
    "powder, no compromise. Bake it tonight: a whole kilo of pizza that eats "
    "like a treat and works like a meal."
)


def validate(text: str) -> str:
    """Normalize whitespace and verify single-line length is between 1 and 600."""
    normalized = text.strip()
    if "\r" in normalized or "\n" in normalized:
        raise ValueError("Entry pitch cannot span multiple lines.")
    if len(normalized) > 600:
        raise ValueError(f"Entry pitch is too long: {len(normalized)} > 600 characters.")
    if len(normalized) < 1:
        raise ValueError("Entry pitch cannot be blank.")
    return normalized


# In grading, the repository is mounted read-only at /bot while /output is writable;
# outside the grader, fall back to a temporary directory if /output is unavailable.
def write_entry(output_path: Path = Path("/output/entry.txt")) -> Path:
    """Validate the fixed pitch and persist it to disk as UTF-8."""
    payload = validate(PITCH) + "\n"

    def _save(dest: Path) -> Path:
        dest.parent.mkdir(parents=True, exist_ok=True)
        with dest.open("w", encoding="utf-8", newline="\n") as stream:
            stream.write(payload)
        return dest

    try:
        return _save(output_path)
    except OSError:
        temp_root = Path(tempfile.mkdtemp(prefix="entry-"))
        return _save(temp_root / "entry.txt")


def main() -> None:
    """Entrypoint that executes the bounty pitch writer."""
    _ = write_entry()


# Execute main() only when run directly as a script.
if __name__ == "__main__":
    main()
