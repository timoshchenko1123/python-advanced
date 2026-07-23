"""
Здесь происходит логика обработки изображения
"""
from pathlib import Path
from typing import Optional
from uuid import uuid4

from celery import group
from PIL import Image, ImageFilter
from werkzeug.utils import secure_filename


BASE_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)


def blur_image(src_filename: str, dst_filename: Optional[str] = None):
    """
    Функция принимает на вход имя входного и выходного файлов.
    Применяет размытие по Гауссу со значением 5.
    """

    src_path = Path(src_filename)
    if not dst_filename:
        dst_filename = src_path.with_name(f'blur_{src_path.name}')

    with Image.open(src_filename) as img:
        img.load()
        new_img = img.filter(ImageFilter.GaussianBlur(5))
        new_img.save(dst_filename)
    return str(dst_filename)


def blur_images(uploaded_files, blur_task):
    saved_paths = []
    for uploaded_file in uploaded_files:
        if not uploaded_file.filename:
            continue

        filename = secure_filename(uploaded_file.filename)
        if not filename:
            continue

        unique_filename = f"{uuid4().hex}_{filename}"
        input_path = UPLOAD_DIR / unique_filename

        uploaded_file.save(input_path)
        saved_paths.append(str(input_path))

    if not saved_paths:
        raise ValueError("нет валидных изображений")

    images_group = group(blur_task.s(image_path) for image_path in saved_paths)
    result = images_group.apply_async()
    result.save()
    return result