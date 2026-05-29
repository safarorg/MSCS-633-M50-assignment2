"""
Biox Systems - QR Code Generator

Install once:  pip install qrcode[pil] opencv-python numpy

Generates a QR code from the URL below and shows it in a window titled "img".
"""

# Enter the URL you want to encode (edit this line for your assignment)
URL = "https://www.bioxsystems.com"

import cv2
import numpy as np
import qrcode


def generate_qr_image(url: str, box_size: int = 10, border: int = 4) -> np.ndarray:
    """Encode *url* as a QR code and return a BGR image for OpenCV."""
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=box_size,
        border=border,
    )
    qr.add_data(url)
    qr.make(fit=True)

    pil_image = qr.make_image(fill_color="black", back_color="white").convert("RGB")
    rgb = np.array(pil_image)
    return cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)


def normalize_url(url: str) -> str:
    url = url.strip()
    if not url:
        raise ValueError("URL cannot be empty.")
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    return url


def main() -> None:
    url = normalize_url(URL)
    print(f"Biox Systems - QR Code Generator")
    print(f"Encoding: {url}")

    qr_image = generate_qr_image(url)
    cv2.imshow("img", qr_image)
    print("\nQR code displayed. Press any key in the image window to close.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
