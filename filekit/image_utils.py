from PIL import Image
from pathlib import Path
from .core import logger, ensure_unique_path


def resize_image(input_path: Path, output_path: Path, width=None, height=None):
    with Image.open(input_path) as img:
        if width and height:
            new_size = (width, height)
        elif width:
            ratio = width / img.width
            new_size = (width, int(img.height * ratio))
        elif height:
            ratio = height / img.height
            new_size = (int(img.width * ratio), height)
        else:
            raise ValueError("Specify width or height")

        resized = img.resize(new_size, Image.Resampling.LANCZOS)
        output_path = ensure_unique_path(output_path)
        resized.save(output_path)
        logger.info(f"Resized {input_path.name} → {output_path}")


def batch_resize(paths, output_dir: Path, width=None, height=None):
    output_dir.mkdir(parents=True, exist_ok=True)
    for p in paths:
        path = Path(p)
        if path.is_dir():
            for img_file in path.rglob("*.png") + path.rglob("*.jpg") + path.rglob("*.jpeg"):
                out = output_dir / img_file.name
                resize_image(img_file, out, width, height)
        else:
            out = output_dir / path.name
            resize_image(path, out, width, height)