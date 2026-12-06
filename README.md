# Perapi File Otomatis

Alat untuk merapikan folder yang berantakan: file dikelompokkan ke subfolder berdasarkan jenisnya. Tersedia sebagai **aplikasi desktop** (Tkinter) dan **perintah terminal**, dengan pratinjau sebelum file dipindahkan dan fitur untuk membatalkan.

## Fitur

- Pratinjau lengkap sebelum ada file yang dipindahkan.
- Batalkan perapian terakhir. Setiap pemindahan langsung dicatat, jadi pembatalan tetap bisa dilakukan walaupun proses sempat terhenti di tengah.
- File dengan nama sama tidak ditimpa: `foto.jpg` menjadi `foto (1).jpg` jika sudah ada.
- Subfolder dan file tersembunyi (nama diawali titik) dilewati.
- Dua cara pakai: tampilan desktop atau terminal.
- Tidak butuh library tambahan, hanya pustaka standar Python.

## Kategori

Pengelompokan berdasarkan ekstensi file (huruf besar dan kecil dianggap sama).

| Folder tujuan | Ekstensi |
| --- | --- |
| Gambar | `.jpg` `.jpeg` `.png` `.gif` `.webp` |
| Dokumen | `.pdf` `.docx` `.doc` `.txt` `.pptx` |
| Data | `.xlsx` `.xls` `.csv` `.json` |
| Video | `.mp4` `.mov` `.mkv` |
| Audio | `.mp3` `.wav` |
| Arsip | `.zip` `.rar` `.7z` |
| Lainnya | ekstensi lain yang tidak dikenal |

Untuk menambah atau mengubah kategori, edit kamus `KATEGORI` di `perapi.py`.

## Instalasi

Membutuhkan Python 3.8 atau lebih baru. Tidak ada paket yang perlu dipasang untuk menjalankan aplikasinya.

Aplikasi desktop memakai Tkinter, yang sudah termasuk di instalasi Python untuk Windows dan macOS. Di Linux, pasang dulu jika belum ada, misalnya `sudo apt install python3-tk`.

## Penggunaan

### Aplikasi desktop

```bash
python app_gui.py
```

1. Klik **Pilih Folder**.
2. Periksa tabel pratinjau: nama file, kategori, dan tujuannya.
3. Klik **Rapikan Sekarang** lalu konfirmasi.
4. Klik **Batalkan Terakhir** jika ingin mengembalikan.

### Terminal

```bash
# Simulasi: hanya menampilkan rencana, tidak memindahkan apa pun
python perapi.py "C:\Users\nama\Downloads"

# Benar-benar memindahkan file
python perapi.py "C:\Users\nama\Downloads" --jalankan

# Mengembalikan perapian terakhir
python perapi.py "C:\Users\nama\Downloads" --batalkan
```

Tanpa opsi apa pun, perintah hanya menjalankan simulasi, jadi aman dicoba lebih dulu.

### Mencoba dengan data contoh

```bash
python buat_dummy.py
python perapi.py folder_contoh
```

`buat_dummy.py` membuat folder `folder_contoh` berisi sepuluh file contoh dengan berbagai ekstensi.

## Cara kerja pembatalan

Setiap perapian dicatat sebagai satu sesi di file `.riwayat_perapi.json` di dalam folder yang dirapikan. Saat dibatalkan, sesi terakhir diambil lalu file dikembalikan ke nama asalnya. File dilewati jika posisi barunya sudah tidak ada atau nama asalnya sudah dipakai file lain, sehingga tidak ada data yang tertimpa. Pembatalan bisa diulang untuk sesi-sesi sebelumnya.

## Tes

```bash
pip install pytest
pytest
```

`test_perapi.py` menguji dua hal: file bisa dirapikan lalu dikembalikan, dan file dengan nama sama tidak ditimpa.

## Struktur proyek

```
perapi.py          # logika kategori, pemindahan, dan pembatalan + perintah terminal
app_gui.py         # tampilan desktop dengan Tkinter
buat_dummy.py      # membuat folder berisi file contoh
test_perapi.py     # pengujian otomatis
```
