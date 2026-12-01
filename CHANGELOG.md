# Catatan Perubahan

Semua perubahan penting pada proyek kalkulator dicatat di file ini,
dari yang terbaru ke yang terlama. Nomor versi mengikuti versi semantik
MAYOR.MINOR.PATCH.

## [Belum dirilis]

### Ditambahkan
- Perpangkatan dicantumkan di daftar fitur README.
- Informasi penulis di `utilitas.py`.

### Diubah
- Deskripsi proyek di README diperjelas.

## [1.1.0] - 2026-12-01

### Ditambahkan
- Fungsi `pangkat(a, b)` di `utilitas.py` dan tampilannya di program utama.
- Panduan pengguna di `docs/PANDUAN.md`.

### Diubah
- Hasil `bagi(a, b)` dibulatkan menjadi dua angka desimal.

## [1.0.1] - 2026-12-01

### Diperbaiki
- Daftar fitur di README disesuaikan dengan fitur yang benar-benar ada.

## [1.0.0] - 2026-12-01

### Ditambahkan
- Fungsi `maksimum(a, b)` untuk mencari bilangan terbesar.
- Bagian Penulis di README.
- Fungsi `kali(a, b)` dan `bagi(a, b)` (dengan pengecekan pembagian nol),
  dikembangkan paralel di branch terpisah lalu digabung.
- Daftar fitur di README.
- Fungsi `kurang(a, b)`.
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
- Judul program menjadi "Kalkulator Sederhana Python".
- `bantuan.py` diganti nama menjadi `utilitas.py` dengan `git mv`, sehingga
  riwayat file tetap tersambung.

### Dihapus
- `catatan.txt`, file sementara yang tidak lagi diperlukan.
- `debug.log` dikeluarkan dari pelacakan (`git rm --cached`) karena file log
  tidak perlu disimpan di repository; file tetap ada di disk.
