"""Write the precomputed picture to /output/entry.png (stdlib only)."""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    source = os.path.join(HERE, "picture.jpg")
    if not os.path.isfile(source) or os.path.getsize(source) == 0:
        raise SystemExit(f"missing picture: {source}")
    os.makedirs("/output", exist_ok=True)
    # Write via a temp name so /output/entry.png is never a partial file.
    tmp = "/output/.entry.png.tmp"
    shutil.copyfile(source, tmp)
    os.replace(tmp, "/output/entry.png")


if __name__ == "__main__":
    main()
