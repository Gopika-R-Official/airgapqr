# qr_player.py
import os
import time
from PIL import Image, ImageTk
import tkinter as tk
from tkinter import Label
from glob import glob

QR_FOLDER = "temp/"
DISPLAY_TIME = 2000  # milliseconds

def show_qr_images():
    root = tk.Tk()
    root.attributes('-fullscreen', True)
    root.configure(bg='black')

    label = Label(root, bg='black')
    label.pack(expand=True)

    qr_files = sorted(glob(os.path.join(QR_FOLDER, "*.png")))

    def loop_images(index=0):
        if index >= len(qr_files):
            root.destroy()
            return
        img = Image.open(qr_files[index])
        img = img.resize((600, 600))  # Optional: resize QR image
        photo = ImageTk.PhotoImage(img)  # ✅ convert correctly
        label.config(image=photo)
        label.image = photo
        root.after(DISPLAY_TIME, lambda: loop_images(index + 1))

    loop_images()
    root.mainloop()

if __name__ == "__main__":
    show_qr_images()
