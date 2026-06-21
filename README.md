# Kuliah Manager 🎓

Sistem Manajemen Kuliah untuk Mahasiswa Indonesia

## Deskripsi

Kuliah Manager adalah aplikasi Python sederhana yang membantu mahasiswa mengelola:
- 📚 Mata kuliah dan nilai
- 📅 Jadwal kuliah mingguan
- ✅ Daftar tugas dan deadline
- 📊 Perhitungan IPK otomatis

## Fitur Utama

### 1. Manajemen Mata Kuliah
- Tambah/hapus mata kuliah
- Input nilai dan konversi grade otomatis (A, B, C, D, E)
- Hitung total SKS
- Perhitungan IPK otomatis

### 2. Jadwal Kuliah
- Atur jadwal kuliah per hari
- Informasi ruangan
- Tampilkan jadwal harian atau mingguan

### 3. Manajemen Tugas
- Catat semua tugas dengan deadline
- Tracking status (Belum Dikerjakan, Selesai, Terkumpul)
- Input nilai tugas

## Instalasi

Tidak perlu instalasi khusus! Cukup pastikan Python 3.6+ sudah terinstall.

```bash
# Clone repository ini
git clone <url-repo>

# Masuk ke direktori
cd kuliah_manager
```

## Cara Menggunakan

### Menjalankan Demo

```bash
python kuliah_manager/main.py
```

### Contoh Penggunaan dalam Kode

```python
from kuliah_manager.manajemen_matkul import MataKuliah, ManajemenKuliah
from kuliah_manager.jadwal_tugas import Tugas, JadwalKuliah, ManajemenTugas

# Buat profil mahasiswa
mahasiswa = ManajemenKuliah("Nama Anda", "NPM Anda")

# Tambah mata kuliah
matkul = MataKuliah("CS101", "Pemrograman Dasar", 3, 1)
mahasiswa.tambah_matkul(matkul)

# Set nilai
matkul.set_nilai(85)

# Lihat ringkasan akademik
mahasiswa.tampilkan_ringkasan()

# Kelola jadwal
jadwal = JadwalKuliah()
jadwal.tambah_jadwal("Senin", "08:00", "Pemrograman Dasar", "R. A101")
jadwal.tampilkan_jadwal()

# Kelola tugas
tugas = Tugas("Tugas Array", "Pemrograman Dasar", "2024-02-10")
manajer_tugas = ManajemenTugas()
manajer_tugas.tambah_tugas(tugas)
```

## Struktur Proyek

```
kuliah_manager/
├── __init__.py              # Package initialization
├── manajemen_matkul.py      # Modul manajemen mata kuliah & IPK
├── jadwal_tugas.py          # Modul jadwal & tugas
├── main.py                  # Script demo & contoh penggunaan
└── README.md                # Dokumentasi
```

## Kontribusi

Silakan fork repository ini dan buat pull request untuk fitur baru atau perbaikan bug.

## Lisensi

Proyek ini dibuat untuk keperluan pembelajaran mahasiswa.

---

**Dibuat dengan ❤️ untuk mahasiswa Indonesia**
