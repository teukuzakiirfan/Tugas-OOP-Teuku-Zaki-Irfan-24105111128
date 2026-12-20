from datetime import datetime
import tkinter as tk
from tkinter import ttk, messagebox


# =========================================================
# MODEL: KELAS-KELAS OOP
# [1] CLASS: Buku, BukuReferensi, Anggota, dan Perpustakaan adalah class.
# [2] ATTRIBUTE: data seperti kode, judul, penulis, dan _stok.
# [3] METHOD: fungsi di dalam class seperti tersedia(), kurangi_stok(), dll.
# =========================================================

# [1] CLASS: cetak biru untuk objek buku.
class Buku:
    """Mewakili satu buku di perpustakaan."""

    # [2] ATTRIBUTE dibuat dan diberi nilai di constructor (__init__).
    def __init__(self, kode, judul, penulis, stok):
        self.kode = kode
        self.judul = judul
        self.penulis = penulis
        # [3] ENCAPSULATION: _stok dibuat sebagai atribut internal (protected-style).
        self._stok = stok

    # [3] ENCAPSULATION: property memberi akses baca terkontrol ke _stok.
    @property
    def stok(self):
        return self._stok

    # [2] METHOD: perilaku/aksi yang dimiliki objek Buku.
    def tersedia(self):
        return self._stok > 0

    # [3] ENCAPSULATION: perubahan stok dilakukan lewat method, bukan akses langsung.
    def kurangi_stok(self):
        if self.tersedia():
            self._stok -= 1
            return True
        return False

    def tambah_stok(self):
        self._stok += 1

    def tampilkan_info(self):
        status = "Tersedia" if self.tersedia() else "Stok habis"
        return f"{self.kode} | {self.judul} | {self.penulis} | {self.stok} | {status}"


# [4] INHERITANCE: BukuReferensi mewarisi class induk Buku.
class BukuReferensi(Buku):
    """Inheritance: BukuReferensi mewarisi atribut dan method dari Buku."""

    def __init__(self, kode, judul, penulis, stok, lokasi):
        super().__init__(kode, judul, penulis, stok)
        self.lokasi = lokasi

    # [5] POLYMORPHISM: method tampilkan_info() menimpa (override) method induk.
    def tampilkan_info(self):
        return super().tampilkan_info() + f" | Rak: {self.lokasi}"


# [1] CLASS: class Anggota menjadi cetak biru data anggota.
class Anggota:
    def __init__(self, nomor, nama):
        self.nomor = nomor
        self.nama = nama


# [1] CLASS: class Perpustakaan mengelola koleksi dan transaksi.
class Perpustakaan:
    def __init__(self, nama):
        self.nama = nama
        self.daftar_buku = {}
        self.riwayat = []

    def tambah_buku(self, buku):
        if buku.kode in self.daftar_buku:
            return False, "Kode buku sudah digunakan."
        self.daftar_buku[buku.kode] = buku
        return True, "Buku berhasil ditambahkan."

    def pinjam_buku(self, anggota, kode):
        buku = self.daftar_buku.get(kode)
        if buku is None:
            return False, "Buku tidak ditemukan."
        if not buku.kurangi_stok():
            return False, "Stok buku sedang kosong."
        self.riwayat.append({
            "anggota": anggota.nama,
            "buku": buku.judul,
            "kode": buku.kode,
            "aksi": "Meminjam",
            "waktu": datetime.now().strftime("%d-%m-%Y %H:%M")
        })
        return True, f"Buku '{buku.judul}' berhasil dipinjam."

    def kembalikan_buku(self, anggota, kode):
        buku = self.daftar_buku.get(kode)
        if buku is None:
            return False, "Buku tidak ditemukan."
        buku.tambah_stok()
        self.riwayat.append({
            "anggota": anggota.nama,
            "buku": buku.judul,
            "kode": buku.kode,
            "aksi": "Mengembalikan",
            "waktu": datetime.now().strftime("%d-%m-%Y %H:%M")
        })
        return True, f"Buku '{buku.judul}' berhasil dikembalikan."


# =========================================================
# GUI: Aplikasi desktop menggunakan Tkinter
# [1] CLASS: AplikasiPerpustakaan adalah class untuk tampilan dan interaksi GUI.
# =========================================================

class AplikasiPerpustakaan:
    BG = "#F4F7FB"
    SIDEBAR = "#14243A"
    PRIMARY = "#2563EB"
    TEXT = "#172B4D"
    MUTED = "#718096"
    WHITE = "#FFFFFF"

    def __init__(self, root):
        self.root = root
        self.root.title("Perpustakaan Pintar | Sistem Manajemen Buku")
        self.root.geometry("1180x740")
        self.root.minsize(980, 640)
        self.root.configure(bg=self.BG)

        # [1] OBJECT: membuat objek dari class Perpustakaan.
        self.perpustakaan = Perpustakaan("Perpustakaan Pintar")
        self._isi_data_awal()
        self._atur_style()
        self._buat_layout()
        self.tampilkan_halaman("dashboard")

    def _isi_data_awal(self):
        # [1] OBJECT: membuat objek Buku dan BukuReferensi dari class masing-masing.
        self.perpustakaan.tambah_buku(
            Buku("B001", "Pemrograman Python", "Andi", 3))
        self.perpustakaan.tambah_buku(
            BukuReferensi("B002", "Dasar OOP", "Budi", 2, "A-02"))
        self.perpustakaan.tambah_buku(
            Buku("B003", "Algoritma Dasar", "Citra", 1))
        self.perpustakaan.tambah_buku(
            Buku("B004", "Basis Data", "Dewi", 0))

    def _atur_style(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Treeview", background=self.WHITE, foreground=self.TEXT,
            fieldbackground=self.WHITE, rowheight=38, borderwidth=0,
            font=("Segoe UI", 10)
        )
        style.configure(
            "Treeview.Heading", background="#EAF0F8", foreground=self.TEXT,
            font=("Segoe UI", 9, "bold"), relief="flat", padding=(10, 12)
        )
        style.map("Treeview", background=[("selected", "#DBEAFE")],
                  foreground=[("selected", self.TEXT)])
        style.configure("TEntry", padding=8, font=("Segoe UI", 10))

    def _buat_layout(self):
        self.sidebar = tk.Frame(self.root, bg=self.SIDEBAR, width=230)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        brand = tk.Frame(self.sidebar, bg=self.SIDEBAR)
        brand.pack(fill="x", padx=22, pady=(28, 35))
        tk.Label(brand, text="▣  PERPUSTAKAAN", bg=self.SIDEBAR,
                 fg="#FFFFFF", font=("Segoe UI", 14, "bold")).pack(anchor="w")
        tk.Label(brand, text="SISTEM MANAJEMEN", bg=self.SIDEBAR,
                 fg="#9FB1C9", font=("Segoe UI", 8, "bold")).pack(anchor="w", padx=29, pady=(4, 0))

        tk.Label(self.sidebar, text="MENU UTAMA", bg=self.SIDEBAR,
                 fg="#8295AE", font=("Segoe UI", 8, "bold")).pack(
                     anchor="w", padx=22, pady=(0, 10))

        self.nav_buttons = {}
        menu = [
            ("dashboard", "▦   Dashboard"),
            ("buku", "▤   Data Buku"),
            ("pinjam", "↗   Peminjaman"),
            ("kembali", "↙   Pengembalian"),
            ("riwayat", "◷   Riwayat Aktivitas"),
        ]
        for key, label in menu:
            btn = tk.Button(
                self.sidebar, text=label, anchor="w", relief="flat",
                bd=0, padx=22, pady=13, cursor="hand2",
                bg=self.SIDEBAR, fg="#D7E1EF",
                activebackground="#243B59", activeforeground="#FFFFFF",
                font=("Segoe UI", 10, "bold"),
                command=lambda k=key: self.tampilkan_halaman(k)
            )
            btn.pack(fill="x", padx=10, pady=2)
            self.nav_buttons[key] = btn

        tk.Frame(self.sidebar, bg="#30445E", height=1).pack(
            fill="x", padx=20, pady=(25, 15))
        tk.Label(self.sidebar, text="PRAKTIKUM OOP", bg=self.SIDEBAR,
                 fg="#9FB1C9", font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=22)
        tk.Label(self.sidebar, text="Python • Tkinter", bg=self.SIDEBAR,
                 fg="#8295AE", font=("Segoe UI", 9)).pack(anchor="w", padx=22, pady=5)

        self.main = tk.Frame(self.root, bg=self.BG)
        self.main.pack(side="left", fill="both", expand=True)

        header = tk.Frame(self.main, bg=self.WHITE, height=72)
        header.pack(fill="x")
        header.pack_propagate(False)
        tk.Label(header, text="Sistem Informasi Perpustakaan",
                 bg=self.WHITE, fg=self.TEXT,
                 font=("Segoe UI", 16, "bold")).pack(side="left", padx=30)
        tk.Label(header, text="ADMINISTRATOR  ●", bg=self.WHITE,
                 fg="#64748B", font=("Segoe UI", 9, "bold")).pack(
                     side="right", padx=30)

        self.content = tk.Frame(self.main, bg=self.BG)
        self.content.pack(fill="both", expand=True, padx=30, pady=25)

    def _bersihkan_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def _judul_halaman(self, judul, subjudul):
        tk.Label(self.content, text=judul, bg=self.BG, fg=self.TEXT,
                 font=("Segoe UI", 21, "bold")).pack(anchor="w")
        tk.Label(self.content, text=subjudul, bg=self.BG, fg=self.MUTED,
                 font=("Segoe UI", 10)).pack(anchor="w", pady=(5, 20))

    def _tombol(self, parent, teks, perintah, warna=None):
        return tk.Button(
            parent, text=teks, command=perintah, cursor="hand2",
            bg=warna or self.PRIMARY, fg="white", activebackground="#1D4ED8",
            activeforeground="white", relief="flat", bd=0,
            padx=16, pady=9, font=("Segoe UI", 9, "bold")
        )

    def tampilkan_halaman(self, halaman):
        self.halaman = halaman
        for key, btn in self.nav_buttons.items():
            btn.configure(bg="#243B59" if key == halaman else self.SIDEBAR)
        self._bersihkan_content()

        if halaman == "dashboard":
            self._halaman_dashboard()
        elif halaman == "buku":
            self._halaman_buku()
        elif halaman == "pinjam":
            self._halaman_transaksi("pinjam")
        elif halaman == "kembali":
            self._halaman_transaksi("kembali")
        elif halaman == "riwayat":
            self._halaman_riwayat()

    def _kartu_statistik(self, parent, judul, nilai, catatan, warna):
        card = tk.Frame(parent, bg=self.WHITE, highlightthickness=1,
                        highlightbackground="#E6ECF3", padx=18, pady=16)
        card.pack(side="left", fill="both", expand=True, padx=(0, 13))
        tk.Label(card, text=judul.upper(), bg=self.WHITE, fg=self.MUTED,
                 font=("Segoe UI", 8, "bold")).pack(anchor="w")
        tk.Label(card, text=str(nilai), bg=self.WHITE, fg=warna,
                 font=("Segoe UI", 25, "bold")).pack(anchor="w", pady=(8, 1))
        tk.Label(card, text=catatan, bg=self.WHITE, fg=self.MUTED,
                 font=("Segoe UI", 8)).pack(anchor="w")

    def _buat_tabel(self, parent, kolom, lebar=None):
        wrap = tk.Frame(parent, bg=self.WHITE, highlightthickness=1,
                        highlightbackground="#E6ECF3")
        wrap.pack(fill="both", expand=True)
        tree = ttk.Treeview(wrap, columns=kolom, show="headings")
        for i, kol in enumerate(kolom):
            tree.heading(kol, text=kol.replace("_", " ").upper())
            tree.column(kol, width=(lebar[i] if lebar else 130),
                        anchor="w", stretch=True)
        scroll = ttk.Scrollbar(wrap, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scroll.set)
        tree.pack(side="left", fill="both", expand=True, padx=1, pady=1)
        scroll.pack(side="right", fill="y")
        tree.tag_configure("habis", foreground="#DC2626")
        tree.tag_configure("tersedia", foreground="#15803D")
        return tree

    def _halaman_dashboard(self):
        self._judul_halaman("Dashboard", "Ringkasan informasi Perpustakaan Pintar.")
        total = len(self.perpustakaan.daftar_buku)
        stok = sum(b.stok for b in self.perpustakaan.daftar_buku.values())
        habis = sum(1 for b in self.perpustakaan.daftar_buku.values() if not b.tersedia())
        aktivitas = len(self.perpustakaan.riwayat)

        cards = tk.Frame(self.content, bg=self.BG)
        cards.pack(fill="x", pady=(0, 22))
        self._kartu_statistik(cards, "Judul Buku", total, "Total koleksi buku", "#2563EB")
        self._kartu_statistik(cards, "Total Stok", stok, "Buku siap dipinjam", "#0F9F6E")
        self._kartu_statistik(cards, "Stok Habis", habis, "Perlu pengembalian / restok", "#DC6B35")
        self._kartu_statistik(cards, "Aktivitas", aktivitas, "Transaksi tercatat", "#7C3AED")

        section = tk.Frame(self.content, bg=self.BG)
        section.pack(fill="both", expand=True)
        top = tk.Frame(section, bg=self.BG)
        top.pack(fill="x", pady=(0, 12))
        tk.Label(top, text="Koleksi Buku", bg=self.BG, fg=self.TEXT,
                 font=("Segoe UI", 13, "bold")).pack(side="left")
        self._tombol(top, "Lihat Semua Buku", lambda: self.tampilkan_halaman("buku")).pack(side="right")
        tree = self._buat_tabel(section, ("kode", "judul", "penulis", "stok", "status"), (90, 260, 180, 70, 130))
        for buku in self.perpustakaan.daftar_buku.values():
            status = "Tersedia" if buku.tersedia() else "Stok habis"
            tree.insert("", "end", values=(buku.kode, buku.judul, buku.penulis,
                                           buku.stok, status),
                        tags=("tersedia" if buku.tersedia() else "habis",))

    def _halaman_buku(self):
        self._judul_halaman("Data Buku", "Kelola koleksi dan ketersediaan buku perpustakaan.")
        bar = tk.Frame(self.content, bg=self.BG)
        bar.pack(fill="x", pady=(0, 13))
        tk.Label(bar, text="Daftar koleksi", bg=self.BG, fg=self.TEXT,
                 font=("Segoe UI", 13, "bold")).pack(side="left")
        self._tombol(bar, "+ Tambah Buku", self._dialog_tambah_buku).pack(side="right")
        self.tree_buku = self._buat_tabel(
            self.content, ("kode", "judul", "penulis", "stok", "status", "rak"),
            (90, 240, 170, 65, 120, 90))
        self._refresh_tabel_buku()

    def _refresh_tabel_buku(self):
        if not hasattr(self, "tree_buku") or not self.tree_buku.winfo_exists():
            return
        for item in self.tree_buku.get_children():
            self.tree_buku.delete(item)
        for buku in self.perpustakaan.daftar_buku.values():
            status = "Tersedia" if buku.tersedia() else "Stok habis"
            rak = buku.lokasi if isinstance(buku, BukuReferensi) else "-"
            self.tree_buku.insert(
                "", "end",
                values=(buku.kode, buku.judul, buku.penulis, buku.stok, status, rak),
                tags=("tersedia" if buku.tersedia() else "habis",)
            )

    def _dialog_tambah_buku(self):
        dialog = tk.Toplevel(self.root)
        dialog.title("Tambah Buku")
        dialog.geometry("430x440")
        dialog.resizable(False, False)
        dialog.configure(bg=self.WHITE)
        dialog.transient(self.root)
        dialog.grab_set()

        tk.Label(dialog, text="Tambah Buku Baru", bg=self.WHITE, fg=self.TEXT,
                 font=("Segoe UI", 17, "bold")).pack(anchor="w", padx=25, pady=(22, 5))
        tk.Label(dialog, text="Isi informasi buku di bawah ini.", bg=self.WHITE,
                 fg=self.MUTED, font=("Segoe UI", 9)).pack(anchor="w", padx=25, pady=(0, 15))

        fields = {}
        for key, label in [("kode", "Kode buku"), ("judul", "Judul buku"),
                           ("penulis", "Nama penulis"), ("stok", "Jumlah stok")]:
            tk.Label(dialog, text=label, bg=self.WHITE, fg=self.TEXT,
                     font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=25, pady=(7, 4))
            entry = ttk.Entry(dialog)
            entry.pack(fill="x", padx=25)
            fields[key] = entry

        referensi = tk.BooleanVar(value=False)
        tk.Checkbutton(dialog, text="Buku referensi (memiliki lokasi rak)",
                       variable=referensi, bg=self.WHITE, fg=self.TEXT,
                       activebackground=self.WHITE).pack(anchor="w", padx=22, pady=12)
        tk.Label(dialog, text="Lokasi rak (opsional)", bg=self.WHITE, fg=self.TEXT,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=25, pady=(0, 4))
        rak_entry = ttk.Entry(dialog)
        rak_entry.pack(fill="x", padx=25)

        def simpan():
            kode = fields["kode"].get().strip().upper()
            judul = fields["judul"].get().strip()
            penulis = fields["penulis"].get().strip()
            try:
                stok = int(fields["stok"].get())
                if stok < 0:
                    raise ValueError
            except ValueError:
                messagebox.showerror("Input tidak valid", "Stok harus berupa angka 0 atau lebih.", parent=dialog)
                return
            if not kode or not judul or not penulis:
                messagebox.showwarning("Data belum lengkap", "Semua kolom wajib diisi.", parent=dialog)
                return
            if referensi.get():
                buku = BukuReferensi(kode, judul, penulis, stok, rak_entry.get().strip() or "-")
            else:
                buku = Buku(kode, judul, penulis, stok)
            sukses, pesan = self.perpustakaan.tambah_buku(buku)
            if not sukses:
                messagebox.showerror("Gagal", pesan, parent=dialog)
                return
            dialog.destroy()
            self.tampilkan_halaman("buku")
            messagebox.showinfo("Berhasil", pesan, parent=self.root)

        self._tombol(dialog, "Simpan Buku", simpan).pack(fill="x", padx=25, pady=(8, 22))

    def _halaman_transaksi(self, jenis):
        pinjam = jenis == "pinjam"
        judul = "Peminjaman Buku" if pinjam else "Pengembalian Buku"
        sub = "Catat peminjaman buku oleh anggota perpustakaan." if pinjam else "Catat buku yang dikembalikan oleh anggota."
        self._judul_halaman(judul, sub)

        panel = tk.Frame(self.content, bg=self.WHITE, padx=25, pady=23,
                         highlightthickness=1, highlightbackground="#E6ECF3")
        panel.pack(fill="x", anchor="n")
        tk.Label(panel, text="Formulir Transaksi", bg=self.WHITE, fg=self.TEXT,
                 font=("Segoe UI", 14, "bold")).pack(anchor="w", pady=(0, 18))

        form = tk.Frame(panel, bg=self.WHITE)
        form.pack(fill="x")
        tk.Label(form, text="Nama anggota", bg=self.WHITE, fg=self.TEXT,
                 font=("Segoe UI", 9, "bold")).grid(row=0, column=0, sticky="w", padx=(0, 18), pady=6)
        nama_entry = ttk.Entry(form, width=34)
        nama_entry.grid(row=1, column=0, sticky="ew", padx=(0, 18), pady=(0, 15))
        nama_entry.insert(0, "Anggota Umum")

        tk.Label(form, text="Kode buku", bg=self.WHITE, fg=self.TEXT,
                 font=("Segoe UI", 9, "bold")).grid(row=0, column=1, sticky="w", pady=6)
        kode_entry = ttk.Entry(form, width=25)
        kode_entry.grid(row=1, column=1, sticky="ew", pady=(0, 15))
        form.columnconfigure(0, weight=1)
        form.columnconfigure(1, weight=1)

        info = tk.Label(panel, text="Masukkan kode buku sesuai daftar koleksi.",
                        bg=self.WHITE, fg=self.MUTED, font=("Segoe UI", 9))
        info.pack(anchor="w", pady=(0, 15))

        def proses():
            nama = nama_entry.get().strip()
            kode = kode_entry.get().strip().upper()
            if not nama or not kode:
                messagebox.showwarning("Data belum lengkap", "Nama anggota dan kode buku wajib diisi.", parent=self.root)
                return
            # [1] OBJECT: membuat objek Anggota saat transaksi dilakukan.
            anggota = Anggota("A001", nama)
            if pinjam:
                sukses, pesan = self.perpustakaan.pinjam_buku(anggota, kode)
            else:
                sukses, pesan = self.perpustakaan.kembalikan_buku(anggota, kode)
            if sukses:
                messagebox.showinfo("Transaksi berhasil", pesan, parent=self.root)
                nama_entry.delete(0, "end")
                nama_entry.insert(0, "Anggota Umum")
                kode_entry.delete(0, "end")
                if self.halaman == "pinjam":
                    self.tampilkan_halaman("pinjam")
                else:
                    self.tampilkan_halaman("kembali")
            else:
                messagebox.showerror("Transaksi gagal", pesan, parent=self.root)

        warna = "#0F9F6E" if pinjam else "#D97706"
        self._tombol(panel, "Proses Peminjaman" if pinjam else "Proses Pengembalian",
                     proses, warna).pack(anchor="w")

        hint = tk.Frame(self.content, bg="#EAF2FF", padx=18, pady=14)
        hint.pack(fill="x", pady=18)
        tk.Label(hint, text="Petunjuk", bg="#EAF2FF", fg="#1D4ED8",
                 font=("Segoe UI", 9, "bold")).pack(anchor="w")
        tk.Label(hint, text="Lihat menu Data Buku untuk memeriksa kode dan stok buku sebelum melakukan transaksi.",
                 bg="#EAF2FF", fg="#355477", font=("Segoe UI", 9),
                 wraplength=760, justify="left").pack(anchor="w", pady=(4, 0))

    def _halaman_riwayat(self):
        self._judul_halaman("Riwayat Aktivitas", "Daftar transaksi peminjaman dan pengembalian buku.")
        bar = tk.Frame(self.content, bg=self.BG)
        bar.pack(fill="x", pady=(0, 13))
        tk.Label(bar, text="Riwayat transaksi", bg=self.BG, fg=self.TEXT,
                 font=("Segoe UI", 13, "bold")).pack(side="left")
        tree = self._buat_tabel(bar, ("waktu", "anggota", "aksi", "kode", "buku"),
                                (145, 170, 125, 85, 280))
        for item in self.perpustakaan.riwayat:
            tree.insert("", "end", values=(item["waktu"], item["anggota"],
                                           item["aksi"], item["kode"], item["buku"]))


# [1] OBJECT: root adalah objek Tk; AplikasiPerpustakaan(...) juga dibuat sebagai objek.
def jalankan():
    root = tk.Tk()
    AplikasiPerpustakaan(root)
    root.mainloop()


if __name__ == "__main__":
    jalankan()
