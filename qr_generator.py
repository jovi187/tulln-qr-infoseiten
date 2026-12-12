from pathlib import Path
import re
from urllib.parse import urlparse

import qrcode
import qrcode.image.svg


def main() -> None:
    url = input("URL für den QR-Code: ").strip()
    parsed_url = urlparse(url)
    if parsed_url.scheme not in ("http", "https") or not parsed_url.netloc:
        raise ValueError("Bitte eine vollständige URL mit http:// oder https:// eingeben.")

    name = re.sub(r"[^a-zA-Z0-9_-]+", "-", parsed_url.netloc).strip("-").lower()
    if not name:
        raise ValueError("Aus der URL konnte kein Dateiname erstellt werden.")

    output_dir = Path(__file__).resolve().parent / "qr-codes"
    output_dir.mkdir(parents=True, exist_ok=True)

    qr = qrcode.QRCode(box_size=10, border=4)
    qr.add_data(url)
    qr.make(fit=True)

    png_path = output_dir / f"{name}.png"
    svg_path = output_dir / f"{name}.svg"
    qr.make_image(fill_color="black", back_color="white").save(png_path)
    qr.make_image(image_factory=qrcode.image.svg.SvgPathImage).save(svg_path)

    print(f"QR-Codes gespeichert:\n- {png_path}\n- {svg_path}")


if __name__ == "__main__":
    main()
