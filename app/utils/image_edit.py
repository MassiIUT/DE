# backend_flask/app/utils/image_edit.py
# Edition d'image côté backend; formulaire multipart 'file' + options.
from PIL import Image, ImageOps
from pathlib import Path
from typing import Optional

def edit_image(src_path: str, out_dir: str, *,
               width: Optional[int] = None,
               height: Optional[int] = None,
               rotate: Optional[int] = None,
               quality: int = 85,
               fmt: Optional[str] = None,
               grayscale: bool = False) -> str:
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    with Image.open(src_path) as im:
        if rotate:
            im = im.rotate(rotate, expand=True)
        if grayscale:
            im = ImageOps.grayscale(im)
        if width or height:
            target = (width or im.width, height or im.height)
            im = ImageOps.fit(im, target, method=Image.Resampling.LANCZOS)
        ext = (fmt or Path(src_path).suffix[1:] or "jpg").lower()
        if ext == "jpeg": ext = "jpg"
        out_path = str(Path(out_dir) / f"{Path(src_path).stem}-edited.{ext}")
        save_params = {"quality": quality} if ext in ("jpg","jpeg","webp","avif") else {}
        if ext == "jpg": save_params["optimize"] = True
        im.save(out_path, format=ext.upper(), **save_params)
        return out_path
