from pathlib import Path


BOT_ROOT = Path(__file__).resolve().parent
SRC_ROOT = BOT_ROOT / "src"
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png"}


def get_image_paths(directory: Path):
    return [
        str(path)
        for path in sorted(directory.iterdir())
        if path.suffix.lower() in IMAGE_EXTENSIONS
    ]


jpg_paths = get_image_paths(SRC_ROOT / "Правиласдачи")
jpg_paths1 = get_image_paths(SRC_ROOT / "Птичкапринимает")

