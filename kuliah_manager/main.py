"""
Script contoh penggunaan Kuliah Manager
"""

from kuliah_manager.manajemen_matkul import MataKuliah, ManajemenKuliah
from kuliah_manager.jadwal_tugas import Tugas, JadwalKuliah, ManajemenTugas


def demo_manajemen_matkul():
    """Demo fitur manajemen mata kuliah"""
    print("\n" + "="*60)
    print("DEMO MANAJEMEN MATA KULIAH")
    print("="*60)
    
    # Buat instance manajemen kuliah
    mahasiswa = ManajemenKuliah("Budi Santoso", "2024001")
    
    # Tambah beberapa mata kuliah
    matkul1 = MataKuliah("CS101", "Pemrograman Dasar", 3, 1)
    matkul2 = MataKuliah("CS102", "Struktur Data", 4, 2)
    matkul3 = MataKuliah("MT101", "Kalkulus I", 3, 1)
    matkul4 = MataKuliah("EN101", "Bahasa Inggris", 2, 1)
    
    mahasiswa.tambah_matkul(matkul1)
    mahasiswa.tambah_matkul(matkul2)
    mahasiswa.tambah_matkul(matkul3)
    mahasiswa.tambah_matkul(matkul4)
    
    # Set nilai untuk beberapa matkul
    matkul1.set_nilai(88)  # A
    matkul2.set_nilai(75)  # B
    matkul3.set_nilai(82)  # B
    
    # Tampilkan ringkasan
    mahasiswa.tampilkan_ringkasan()


def demo_jadwal_dan_tugas():
    """Demo fitur jadwal dan tugas"""
    print("\n" + "="*60)
    print("DEMO JADWAL DAN TUGAS")
    print("="*60)
    
    # Demo Jadwal Kuliah
    jadwal = JadwalKuliah()
    jadwal.tambah_jadwal("Senin", "08:00", "Pemrograman Dasar", "R. A101")
    jadwal.tambah_jadwal("Senin", "10:00", "Kalkulus I", "R. B202")
    jadwal.tambah_jadwal("Selasa", "09:00", "Struktur Data", "R. A102")
    jadwal.tambah_jadwal("Rabu", "13:00", "Bahasa Inggris", "R. C303")
    
    jadwal.tampilkan_jadwal()
    
    # Demo Manajemen Tugas
    manajer_tugas = ManajemenTugas()
    
    tugas1 = Tugas("Tugas Array", "Pemrograman Dasar", "2024-02-10")
    tugas2 = Tugas("Soal Linked List", "Struktur Data", "2024-02-12")
    tugas3 = Tugas("Integral Tentu", "Kalkulus I", "2024-02-15")
    
    manajer_tugas.tambah_tugas(tugas1)
    manajer_tugas.tambah_tugas(tugas2)
    manajer_tugas.tambah_tugas(tugas3)
    
    # Selesaikan dan kumpulkan tugas pertama
    tugas1.selesaikan()
    tugas1.terkumpul()
    
    # Tampilkan semua tugas
    manajer_tugas.tampilkan_semua_tugas()


def main():
    """Fungsi utama"""
    print("\n" + "#"*60)
    print("# SELAMAT DATANG DI KULIAH MANAGER")
    print("# Sistem Manajemen Kuliah untuk Mahasiswa")
    print("#"*60)
    
    demo_manajemen_matkul()
    demo_jadwal_dan_tugas()
    
    print("\n" + "="*60)
    print("Demo selesai! Silakan modifikasi script ini sesuai kebutuhan.")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
