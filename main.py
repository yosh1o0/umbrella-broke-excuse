"""The umbrella's own excuse, one sentence (<=200 chars)."""
import os

LINE = (
    "In my defense, three years dripping in your hallway without one "
    "thank-you, and when that gust hit outside the station it sounded "
    "exactly like early retirement."
)


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"{len(LINE)} chars")


if __name__ == "__main__":
    main()
