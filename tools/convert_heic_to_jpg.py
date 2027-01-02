# pip install pillow pillow-heif

from pathlib import Path
import shutil
from PIL import Image
from pillow_heif import register_heif_opener

register_heif_opener()

# downloaded images folder
src = Path("C:/Users/User/Documents/Uni - Data Science/Fall Semester 2026/Capstone/Multi-Label-Plant-Recognition-for-Unstandardized-Multi-Crop-Field-Imagery/data/SK/farmers_photos")   
# new images folder, originals stay untouched     
dst = Path("C:/Users/User/Documents/Uni - Data Science/Fall Semester 2026/Capstone/Multi-Label-Plant-Recognition-for-Unstandardized-Multi-Crop-Field-Imagery/data/SK/farmers_photos_jpg")    

for f in src.rglob("*"):
    ext = f.suffix.lower()
    if ext not in {".heic", ".heif", ".jpg", ".jpeg", ".png", ".webp"}:
        continue
    out = dst / f.relative_to(src)
    out.parent.mkdir(parents=True, exist_ok=True)

    if ext in {".heic", ".heif"}:
        out = out.with_suffix(".jpg")
        if out.exists():
            out = out.with_name(out.stem + "_heic.jpg")  # avoid name clashes
        img = Image.open(f)
        exif = img.info.get("exif")
        extra = {"exif": exif} if exif else {}
        img.convert("RGB").save(out, quality=95, **extra)
    else:
        if out.exists():
            out = out.with_name(out.stem + "_original" + out.suffix)
        shutil.copy2(f, out)