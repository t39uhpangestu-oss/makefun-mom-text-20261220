# One-line mom text: writes the entry line to entry.txt.
from pathlib import Path

LINE = (
    "HI HONEY THIS IS MOM. WHY IS EVERYONE IN THIS CHAT. "
    "ALSO YOUR FATHER SAYS THE WIFI IS DOWN. LOVE MOM"
)


def main() -> None:
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "entry.txt").write_text(LINE, encoding="utf-8")
            return
        except OSError:
            continue
    raise RuntimeError("entry.txt could not be written")


if __name__ == "__main__":
    main()
