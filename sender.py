from utils.chunker import chunk_file
import qrcode
import os

INPUT_FILE = "sample_file.txt"  # Make sure this file exists
CHUNK_SIZE = 200  # bytes
OUTPUT_DIR = "temp"

os.makedirs(OUTPUT_DIR, exist_ok=True)

chunks = chunk_file(INPUT_FILE, CHUNK_SIZE)

for idx, chunk in enumerate(chunks):
    qr = qrcode.make(chunk)
    qr.save(os.path.join(OUTPUT_DIR, f"chunk_{idx:03d}.png"))

print(f"✅ {len(chunks)} QR codes generated in '{OUTPUT_DIR}' folder.")
