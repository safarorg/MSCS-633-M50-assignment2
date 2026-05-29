# Biox Systems — QR Code Generator

Python application that encodes a URL into a QR code and displays it in a desktop window titled **img**, matching the hands-on assignment layout.

QR codes were invented in 1994 by Denso Wave (Japan) as a two-dimensional, machine-readable way to store information such as web links.

## Requirements

- Python 3.9 or newer
- Dependencies listed in `requirements.txt`

## Setup

From this folder:

```bash
cd biox-qr-generator
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Or install packages directly:

```bash
pip install qrcode[pil] opencv-python numpy
```

## Usage

1. Open `qr_generator.py` and set the URL at the top of the file:

   ```python
   URL = "https://example.com"
   ```

2. Run the script:

   ```bash
   python qr_generator.py
   ```

3. A window titled **img** opens with the QR code on a white background.

4. Press any key while the image window is focused to close it.

Scan the QR code with a phone camera or QR reader app to open the encoded URL.

## Project structure

| File | Description |
|------|-------------|
| `qr_generator.py` | Main script: builds the QR code and displays it with OpenCV |
| `requirements.txt` | Python package dependencies |
| `README.md` | This file |

## How it works

1. The URL in `URL` is normalized (adds `https://` if missing).
2. The `qrcode` library generates a black-and-white QR image.
3. OpenCV shows the image in a window named `img` via `cv2.imshow()`.

## Assignment notes

- Edit `URL` in `qr_generator.py` before each run.
- Expected output: a standard QR code in a window titled **img** (see assignment reference image *Picture1 hands on assignment 2.png*).
- Window title bar appearance may differ by operating system; the QR content and window name should match the assignment.

## Troubleshooting

| Issue | Fix |
|-------|-----|
| `No module named 'cv2'` | Run `pip install opencv-python` |
| `No module named 'qrcode'` | Run `pip install "qrcode[pil]"` |
| Window does not appear | Click the **img** window; ensure you are not running over SSH without a display |
| Empty URL error | Set a non-empty value for `URL` in `qr_generator.py` |
