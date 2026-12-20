# Sistem Perpustakaan Pintar — Praktikum OOP

Aplikasi desktop sederhana untuk mengelola koleksi buku perpustakaan. Dibuat menggunakan **Python 3** dan **Tkinter** (GUI desktop bawaan Python).

## Fitur aplikasi
- Dashboard ringkasan jumlah judul, total stok, stok habis, dan aktivitas.
- Melihat daftar koleksi buku.
- Menambahkan buku baru.
- Menambahkan buku referensi beserta lokasi rak.
- Mencatat peminjaman buku (stok berkurang otomatis).
- Mencatat pengembalian buku (stok bertambah otomatis).
- Melihat riwayat transaksi.

## Konsep OOP yang diterapkan
1. **Class dan Object:** class `Buku`, `BukuReferensi`, `Anggota`, `Perpustakaan`, dan `AplikasiPerpustakaan`; objek dibuat saat aplikasi berjalan.
2. **Attribute dan Method:** atribut contohnya `judul`, `penulis`, `_stok`; method contohnya `tampilkan_info()`, `pinjam_buku()`, dan `kembalikan_buku()`.
3. **Encapsulation:** stok disimpan pada atribut `_stok`, dibaca melalui property `stok`, dan diubah melalui `kurangi_stok()` / `tambah_stok()`.
4. **Inheritance:** `BukuReferensi` mewarisi class `Buku`.
5. **Polymorphism:** `BukuReferensi` menimpa method `tampilkan_info()` milik class `Buku`.

## Peta penanda konsep OOP di dalam `main.py`

Cari komentar dengan nomor `[1]` sampai `[5]` di source code:

| Penanda | Konsep | Bagian kode yang perlu ditunjukkan |
|---|---|---|
| `[1]` | Class dan Object | Definisi `class Buku`, `class Anggota`, `class Perpustakaan`; pembuatan objek `Buku(...)`, `Anggota(...)`, dan `Perpustakaan(...)`. |
| `[2]` | Attribute dan Method | Atribut seperti `self.kode`, `self.judul`, `self._stok`; method seperti `tersedia()` dan `tampilkan_info()`. |
| `[3]` | Encapsulation | Atribut internal `self._stok`, property `stok`, serta method `kurangi_stok()` dan `tambah_stok()`. |
| `[4]` | Inheritance | `class BukuReferensi(Buku)` dan pemanggilan `super().__init__(...)`. |
| `[5]` | Polymorphism | `BukuReferensi` melakukan override pada method `tampilkan_info()` milik `Buku`. |

## Persyaratan
- Python 3.9 atau lebih baru.
- Tkinter (biasanya sudah termasuk dalam instalasi Python resmi di Windows).
- Tidak membutuhkan instalasi library pihak ketiga.

## Cara menjalankan di Windows / VS Code
1. Extract ZIP.
2. Buka folder `Tugas-OOP-Sistem-Perpustakaan-GUI` di VS Code.
3. Buka terminal pada folder project.
4. Jalankan:

   ```powershell
   python main.py
   ```

   Jika perintah `python` tidak dikenali, coba:

   ```powershell
   py main.py
   ```

5. Jendela aplikasi desktop akan terbuka. Gunakan menu di sidebar kiri untuk berpindah halaman.

## Struktur folder

```text
Tugas-OOP-Sistem-Perpustakaan-GUI/
├── main.py
├── README.md
└── screenshots/
    └── README.txt
```

## Screenshot hasil program
Jalankan aplikasi di komputer sendiri, lalu ambil screenshot jendela GUI yang benar-benar tampil. Simpan sebagai `screenshots/hasil-program.png` dan unggah bersama source code ke GitHub.

> Screenshot belum disertakan karena harus diambil dari hasil aplikasi yang dijalankan di komputer pengguna.

## Catatan
Data buku dan riwayat transaksi disimpan sementara di memori selama aplikasi berjalan. Data akan kembali ke data awal saat aplikasi ditutup. Database belum digunakan karena fokus tugas ini adalah penerapan konsep OOP.
