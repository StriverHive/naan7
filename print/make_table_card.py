"""Make the printable Naan 7 table card (A6, 300 dpi) with a QR code for the menu address.

Usage:
    pip install "qrcode[pil]" pillow
    python make_table_card.py https://yourdomain.com/menu

Writes table-card.png (ready to print) and menu-qr.png (QR code only) next to this script.
"""
import pathlib
import sys

import qrcode
from PIL import Image, ImageDraw, ImageFont

ADDRESS = "44 rue Paris, 91100 Corbeil-Essonnes"   # keep in sync with the menu
PHONE = "06 05 78 47 24"

HERE = pathlib.Path(__file__).resolve().parent
ASSETS = HERE / "assets"
W, H = 1240, 1748                                   # A6 at 300 dpi
BLACK, YELLOW, WHITE, GREY = (13, 13, 13), (255, 197, 43), (255, 255, 255), (190, 190, 195)


def font(name, size):
    return ImageFont.truetype(str(ASSETS / name), size)


def main():
    if len(sys.argv) != 2 or not sys.argv[1].startswith(("https://", "http://")):
        raise SystemExit("Usage: python make_table_card.py https://yourdomain.com/menu")
    url = sys.argv[1]

    # QR code with high error correction, scaled by a whole number so every module stays sharp
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H, box_size=1, border=0)
    q.add_data(url)
    q.make(fit=True)
    modules = q.modules_count
    box = 740
    scale = box // modules
    code = q.make_image(fill_color="#0d0d0d", back_color="white").convert("RGB")
    code = code.resize((modules * scale, modules * scale), Image.NEAREST)
    qr_only = Image.new("RGB", (code.width + 8 * scale, code.height + 8 * scale), WHITE)
    qr_only.paste(code, (4 * scale, 4 * scale))
    qr_only.save(HERE / "menu-qr.png")

    card = Image.new("RGB", (W, H), BLACK)
    d = ImageDraw.Draw(card)

    logo = Image.open(ASSETS / "logo-transparent.png").convert("RGBA")
    lw = 700
    logo = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
    card.paste(logo, ((W - lw) // 2, 52), logo)

    sticker = Image.open(ASSETS / "halal-sticker.png").convert("RGBA")
    sticker = sticker.resize((178, 178), Image.LANCZOS).rotate(12, resample=Image.BICUBIC, expand=True)
    card.paste(sticker, (1012, 48), sticker)

    def centre(y, text, f, fill):
        d.text(((W - d.textlength(text, font=f)) / 2, y), text, font=f, fill=fill)

    centre(338, "UN SEUL NUMÉRO, TOUS VOS PLAISIRS !", font("Anton-Regular.ttf", 54), YELLOW)

    top = 480
    d.rounded_rectangle([(W - box) // 2 - 40, top - 40, (W + box) // 2 + 40, top + box + 40], radius=48, fill=WHITE)
    card.paste(code, ((W - code.width) // 2, top + (box - code.height) // 2))

    centre(1322, "SCANNEZ POUR VOIR LA CARTE", font("Anton-Regular.ttf", 86), WHITE)
    centre(1438, "SCAN FOR THE MENU · ENGLISH AVAILABLE", font("Anton-Regular.ttf", 46), YELLOW)
    centre(1508, "Ouvrez l'appareil photo de votre téléphone", font("DejaVuSans.ttf", 34), GREY)
    d.line([(140, 1578), (W - 140, 1578)], fill=(58, 58, 60), width=3)
    centre(1600, ADDRESS, font("DejaVuSans.ttf", 40), WHITE)
    centre(1658, PHONE, font("DejaVuSans-Bold.ttf", 44), YELLOW)

    card.save(HERE / "table-card.png", dpi=(300, 300))
    print(f"Wrote table-card.png (A6, 300 dpi) and menu-qr.png for {url}")


if __name__ == "__main__":
    main()
