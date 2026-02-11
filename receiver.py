import cv2
import base64
from utils.file_rebuilder import rebuild_file

output_file = "reconstructed_output.txt"
collected_chunks = []

cap = cv2.VideoCapture(0)
detector = cv2.QRCodeDetector()

print("📷 Scan QR codes one by one. Press 'q' to stop scanning.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    data, _, _ = detector.detectAndDecode(frame)
    if data:
        chunk = data.encode('latin1')
        if chunk not in collected_chunks:
            collected_chunks.append(chunk)
            print(f"📦 Collected chunk {len(collected_chunks)}")

    cv2.imshow("QR Scanner", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

rebuild_file(collected_chunks, output_file)
print(f"✅ File reconstructed as '{output_file}'")
