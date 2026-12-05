"""Tampilan desktop untuk Perapi File. Jalankan: python app_gui.py"""
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

from perapi import batalkan, rapikan, rencana

BG, PANEL, BARIS, GARIS = "#0f0b18", "#181226", "#1d1630", "#33264f"
TEKS, REDUP, AKSEN, AKSEN_TERANG = "#efeaff", "#9d94bb", "#9333ea", "#a855f7"
FONT = "Segoe UI"


class Aplikasi(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Perapi File Otomatis")
        self.geometry("860x580")
        self.minsize(700, 460)
        self.configure(bg=BG)
        self.folder = None
        self.atur_gaya()
        self.buat_tampilan()

    def atur_gaya(self):
        s = ttk.Style(self)
        s.theme_use("clam")  # tema yang warnanya bisa diubah
        s.configure("TButton", background=PANEL, foreground=TEKS, bordercolor=GARIS,
                    lightcolor=PANEL, darkcolor=PANEL, padding=(18, 9), font=(FONT, 10))
        s.map("TButton", background=[("disabled", BG), ("active", GARIS)],
              foreground=[("disabled", "#5d5575")])
        s.configure("Utama.TButton", background=AKSEN, lightcolor=AKSEN, darkcolor=AKSEN,
                    bordercolor=AKSEN, foreground="white", font=(FONT, 10, "bold"))
        s.map("Utama.TButton", background=[("disabled", BARIS), ("active", AKSEN_TERANG)],
              lightcolor=[("disabled", BARIS)], darkcolor=[("disabled", BARIS)])
        s.configure("Treeview", background=PANEL, fieldbackground=PANEL, foreground=TEKS,
                    rowheight=32, borderwidth=0, font=(FONT, 10))
        s.configure("Treeview.Heading", background=BARIS, foreground=REDUP, relief="flat",
                    padding=8, font=(FONT, 9, "bold"))
        s.map("Treeview.Heading", background=[("active", BARIS)])
        s.map("Treeview", background=[("selected", AKSEN)])
        s.configure("Vertical.TScrollbar", background=GARIS, troughcolor=PANEL,
                    bordercolor=PANEL, arrowcolor=REDUP)

    def teks(self, induk, isi, ukuran=10, warna=TEKS, tebal=False, bg=BG):
        gaya = (FONT, ukuran, "bold") if tebal else (FONT, ukuran)
        return tk.Label(induk, text=isi, font=gaya, fg=warna, bg=bg, anchor="w")

    def kartu(self, induk):
        return tk.Frame(induk, bg=PANEL, highlightbackground=GARIS, highlightthickness=1)

    def buat_tampilan(self):
        isi = tk.Frame(self, bg=BG, padx=24, pady=20)
        isi.pack(fill="both", expand=True)

        self.teks(isi, "Perapi File Otomatis", 20, tebal=True).pack(fill="x")
        self.teks(isi, "Pilih folder, periksa pratinjau, lalu rapikan.", warna=REDUP).pack(fill="x")

        # pemilih folder
        pilih = self.kartu(isi)
        pilih.pack(fill="x", pady=(16, 12))
        ttk.Button(pilih, text="Pilih Folder", style="Utama.TButton",
                   command=self.pilih).pack(side="right", padx=12, pady=12)
        self.label = self.teks(pilih, "Belum ada folder dipilih", warna=REDUP, bg=PANEL)
        self.label.config(width=1)  # path panjang tidak mendorong tombol
        self.label.pack(side="left", fill="x", expand=True, padx=14)

        # ringkasan
        baris = tk.Frame(isi, bg=BG)
        baris.pack(fill="x", pady=(0, 12))
        self.angka = {}
        for i, (kunci, judul) in enumerate([("file", "File ditemukan"), ("kategori", "Kategori")]):
            kotak = self.kartu(baris)
            kotak.grid(row=0, column=i, sticky="ew", padx=(0 if i == 0 else 12, 0))
            baris.columnconfigure(i, weight=1, uniform="a")
            self.teks(kotak, judul, 9, REDUP, bg=PANEL).pack(fill="x", padx=14, pady=(8, 0))
            self.angka[kunci] = self.teks(kotak, "0", 20, tebal=True, bg=PANEL)
            self.angka[kunci].pack(fill="x", padx=14, pady=(0, 8))

        # tombol dipasang sebelum tabel agar selalu terlihat
        bawah = tk.Frame(isi, bg=BG)
        bawah.pack(side="bottom", fill="x", pady=(14, 0))
        self.status = self.teks(bawah, "Siap", warna=REDUP)
        self.status.pack(side="left")
        self.btn_rapikan = ttk.Button(bawah, text="Rapikan Sekarang", style="Utama.TButton",
                                      command=self.jalankan, state="disabled")
        self.btn_rapikan.pack(side="right")
        self.btn_batal = ttk.Button(bawah, text="Batalkan Terakhir",
                                    command=self.kembalikan, state="disabled")
        self.btn_batal.pack(side="right", padx=10)

        # tabel pratinjau
        tengah = self.kartu(isi)
        tengah.pack(fill="both", expand=True)
        self.tabel = ttk.Treeview(tengah, columns=("file", "kategori", "tujuan"), show="headings")
        for kolom, judul, lebar in [("file", "NAMA FILE", 280), ("kategori", "KATEGORI", 130),
                                    ("tujuan", "TUJUAN", 300)]:
            self.tabel.heading(kolom, text=judul, anchor="w")
            self.tabel.column(kolom, width=lebar, anchor="w")
        self.tabel.tag_configure("genap", background=BARIS)
        gulir = ttk.Scrollbar(tengah, orient="vertical", command=self.tabel.yview)
        self.tabel.configure(yscrollcommand=gulir.set)
        gulir.pack(side="right", fill="y")
        self.tabel.pack(side="left", fill="both", expand=True)

    def pilih(self):
        pilihan = filedialog.askdirectory(title="Pilih folder yang akan dirapikan")
        if pilihan:
            self.folder = Path(pilihan)
            self.label.config(text=str(self.folder), fg=TEKS)
            self.btn_batal.config(state="normal")
            self.muat()

    def muat(self, pesan=None):
        """Menampilkan pratinjau, belum memindahkan apa pun."""
        self.tabel.delete(*self.tabel.get_children())
        try:
            daftar = rencana(self.folder)
        except OSError as e:
            daftar, pesan = [], "Folder tidak bisa dibaca"
            messagebox.showerror("Gagal membaca folder", str(e))
        for i, (asal, tujuan) in enumerate(daftar):
            nama = tujuan.parent.name
            self.tabel.insert("", "end", values=(asal.name, nama, f"{nama}/{tujuan.name}"),
                              tags=("genap",) if i % 2 else ())
        self.angka["file"].config(text=len(daftar))
        self.angka["kategori"].config(text=len({t.parent.name for _, t in daftar}))
        self.btn_rapikan.config(state="normal" if daftar else "disabled")
        self.status.config(text=pesan or f"{len(daftar)} file siap dirapikan")

    def proses(self, fungsi, kata):
        try:
            self.muat(f"{fungsi(self.folder)} file {kata}")
        except (OSError, ValueError) as e:
            messagebox.showerror("Gagal", str(e))
            self.muat()

    def jalankan(self):
        jumlah = len(self.tabel.get_children())
        if messagebox.askyesno("Konfirmasi", f"Pindahkan {jumlah} file di:\n{self.folder}?"):
            self.proses(rapikan, "dipindahkan")

    def kembalikan(self):
        self.proses(batalkan, "dikembalikan")


if __name__ == "__main__":
    Aplikasi().mainloop()