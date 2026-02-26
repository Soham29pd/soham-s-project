# edit_name.py
import cv2
import pytesseract
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from rembg import remove
import re
import os

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def process_image(
    image_path,
    prompt,
    old_name=None,
    new_name=None,
    output_path="outputs/result.png"
):
    img = cv2.imread(image_path)
    orig = img.copy()

    data = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT)

    h, w, _ = img.shape
    mask = np.zeros((h, w), dtype=np.uint8)

    for i, text in enumerate(data["text"]):
        if old_name and old_name.lower() in text.lower():
            x, y, bw, bh = (
                data["left"][i],
                data["top"][i],
                data["width"][i],
                data["height"][i],
            )
            cv2.rectangle(mask, (x, y), (x + bw, y + bh), 255, -1)

    if np.any(mask):
        img = cv2.inpaint(img, mask, 3, cv2.INPAINT_TELEA)

    pil_img = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    draw = ImageDraw.Draw(pil_img)

    for i, text in enumerate(data["text"]):
        if old_name and old_name.lower() in text.lower():
            x, y = data["left"][i], data["top"][i]
            size = max(20, data["height"][i] + 5)
            try:
                font = ImageFont.truetype("arial.ttf", size)
            except:
                font = ImageFont.load_default()
            draw.text((x, y), new_name, fill=(0, 0, 0), font=font)

    if "remove background" in prompt.lower():
        pil_img = remove(pil_img)

    pil_img.save(output_path)
    return output_path
