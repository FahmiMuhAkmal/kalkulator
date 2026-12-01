# Catatan Perubahan

Semua perubahan penting pada proyek kalkulator dicatat di file ini,
dari yang terbaru ke yang terlama.

## [Belum dirilis]

### Ditambahkan
- Pola `venv/` dan `*.tmp` di `.gitignore` agar lingkungan virtual dan file
  sementara tidak ikut dilacak.
- Komentar penjelas pada fungsi `tambah` dan blok utama program.
- File `.gitignore` untuk mengabaikan `__pycache__/`, `*.pyc`, `*.log`, dan
  `*.env` (file hasil kompilasi, log, dan file rahasia).
- Fungsi bantu `format_hasil()` agar tampilan hasil setiap operasi seragam.
- Petunjuk cara menjalankan program di README.
- Fungsi `tambah(a, b)` sebagai operasi pertama kalkulator.
- README berisi judul, deskripsi singkat, dan nama pembuat proyek.

### Diubah
- `bantuan.py` diganti nama menjadi `utilitas.py` dengan `git mv`, sehingga
  riwayat file tetap tersambung.

### Dihapus
- `catatan.txt`, file sementara yang tidak lagi diperlukan.
- `debug.log` dikeluarkan dari pelacakan (`git rm --cached`) karena file log
  tidak perlu disimpan di repository; file tetap ada di disk.
