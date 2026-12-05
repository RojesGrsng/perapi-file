"""Membuat folder berisi file contoh (isinya teks dummy)."""
from pathlib import Path

NAMA = ["foto_liburan.jpg", "logo.png", "laporan.pdf", "catatan.txt", "penjualan.xlsx",
        "pelanggan.csv", "tutorial.mp4", "rekaman.mp3", "cadangan.zip", "skrip.xyz"]

folder = Path("folder_contoh")
folder.mkdir(exist_ok=True)
for nama in NAMA:
    (folder / nama).write_text("file dummy")
print(f"{len(NAMA)} file dibuat di {folder}")