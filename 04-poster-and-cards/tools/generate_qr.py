"""Generate and verify the QR code that points to the VoltCore Embedded one-pager."""
from pathlib import Path

import segno
import zxingcpp
from PIL import Image

URL = "https://sergey20062006.github.io/voltcore-embedded/company-site/"
OUT = Path(__file__).resolve().parent.parent

qr = segno.make(URL, error="m", micro=False)
svg_path = OUT / "qr-company-site.svg"
png_path = OUT / "qr-company-site.png"

qr.save(str(svg_path), scale=10, border=4, dark="#0B1120", light="#FFFFFF")
qr.save(str(png_path), scale=12, border=4, dark="#0B1120", light="#FFFFFF")

results = zxingcpp.read_barcodes(Image.open(png_path))
assert len(results) == 1, f"expected exactly 1 barcode, got {len(results)}"
assert results[0].text == URL, f"decoded {results[0].text!r} != {URL!r}"
print("QR OK:", results[0].text)
