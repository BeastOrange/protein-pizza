"""make.fun bounty entry: 1 kg high-protein pizza pitch."""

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
    """Validate that text is a single-line pitch of 1..600 characters."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("Pitch must not be empty.")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("Pitch must be a single line without newlines.")
    if len(cleaned) > 600:
        raise ValueError(f"Pitch exceeds 600 characters ({len(cleaned)}).")
    return cleaned


def write_entry(output_path: Path = Path("/output/entry.txt")) -> Path:
    """Validate the pitch and write it to output_path, falling back on OSError."""
    pitch = validate(PITCH)
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        target = output_path
        with target.open("w", encoding="utf-8", newline="\n") as f:
            f.write(pitch + "\n")
    except OSError:
        fallback_dir = Path(tempfile.mkdtemp(prefix="protein-pizza-"))
        target = fallback_dir / "entry.txt"
        with target.open("w", encoding="utf-8", newline="\n") as f:
            f.write(pitch + "\n")
    return target


def main() -> None:
    """Run the bounty entry generator."""
    write_entry()


if __name__ == "__main__":
    main()
