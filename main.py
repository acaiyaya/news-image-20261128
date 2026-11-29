from os import environ
from pathlib import Path
from shutil import copyfile


def main():
    entry = Path(__file__).resolve().with_name("entry.png")
    output_dir = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_entry = output_dir / entry.name
    if output_entry.resolve() != entry:
        copyfile(entry, output_entry)


if __name__ == "__main__":
    main()
