"""Perapi File Otomatis: memindahkan file ke subfolder berdasarkan jenisnya."""
import argparse
import json
from pathlib import Path

KATEGORI = {
    "Gambar": {".jpg", ".jpeg", ".png", ".gif", ".webp"},
    "Dokumen": {".pdf", ".docx", ".doc", ".txt", ".pptx"},
    "Data": {".xlsx", ".xls", ".csv", ".json"},
    "Video": {".mp4", ".mov", ".mkv"},
    "Audio": {".mp3", ".wav", ".m4a"},v"},
    "Arsip": {".zip", ".rar", ".7z"},
}
RIWAYAT = ".riwayat_perapi.json"


def kategori(file):
    for nama, ekstensi in KATEGORI.items():
        if file.suffix.lower() in ekstensi:
            return nama
    return "Lainnya"


def nama_unik(tujuan):
    """foto.jpg -> foto (1).jpg jika sudah ada, agar tidak menimpa file."""
    hasil, nomor = tujuan, 1
    while hasil.exists():
        hasil = tujuan.with_name(f"{tujuan.stem} ({nomor}){tujuan.suffix}")
        nomor += 1
    return hasil


def rencana(folder):
    """Daftar (asal, tujuan). Subfolder dan file tersembunyi dilewati."""
    return [
        (f, nama_unik(folder / kategori(f) / f.name))
        for f in sorted(folder.iterdir())
        if f.is_file() and not f.name.startswith(".")
    ]


def rapikan(folder):
    catatan = folder / RIWAYAT
    riwayat = json.loads(catatan.read_text()) if catatan.exists() else []
    daftar = rencana(folder)
    if not daftar:
        return 0
    sesi = []
    riwayat.append(sesi)
    for asal, tujuan in daftar:
        tujuan.parent.mkdir(exist_ok=True)
        asal.rename(tujuan)
        sesi.append([asal.name, str(tujuan.relative_to(folder))])
        catatan.write_text(json.dumps(riwayat))  # dicatat per file, aman jika terhenti
    return len(sesi)


def batalkan(folder):
    """Mengembalikan file dari sesi perapian terakhir."""
    catatan = folder / RIWAYAT
    riwayat = json.loads(catatan.read_text()) if catatan.exists() else []
    if not riwayat:
        return 0
    jumlah = 0
    for nama_asal, posisi in reversed(riwayat.pop()):
        sumber, tujuan = folder / posisi, folder / nama_asal
        if sumber.exists() and not tujuan.exists():
            sumber.rename(tujuan)
            jumlah += 1
    catatan.write_text(json.dumps(riwayat))
    return jumlah


def main():
    p = argparse.ArgumentParser(description="Rapikan file berdasarkan jenisnya.")
    p.add_argument("folder", type=Path)
    aksi = p.add_mutually_exclusive_group()
    aksi.add_argument("--jalankan", action="store_true", help="benar-benar pindahkan file")
    aksi.add_argument("--batalkan", action="store_true", help="kembalikan perapian terakhir")
    args = p.parse_args()

    if not args.folder.is_dir():
        p.error(f"Folder tidak ditemukan: {args.folder}")

    if args.batalkan:
        print(f"{batalkan(args.folder)} file dikembalikan.")
    elif args.jalankan:
        print(f"{rapikan(args.folder)} file dipindahkan.")
    else:
        daftar = rencana(args.folder)
        for asal, tujuan in daftar:
            print(f"{asal.name}  ->  {tujuan.parent.name}/{tujuan.name}")
        print(f"\nSimulasi: {len(daftar)} file. Tambahkan --jalankan untuk memindahkan.")


if __name__ == "__main__":
    main()
