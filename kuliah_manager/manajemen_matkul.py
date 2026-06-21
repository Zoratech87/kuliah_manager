"""
Modul untuk manajemen mata kuliah mahasiswa
"""

class MataKuliah:
    """Kelas untuk merepresentasikan mata kuliah"""
    
    def __init__(self, kode, nama, sks, semester):
        self.kode = kode
        self.nama = nama
        self.sks = sks
        self.semester = semester
        self.nilai = None
        self.grade = None
    
    def set_nilai(self, nilai_angka):
        """Set nilai dan grade untuk mata kuliah"""
        self.nilai = nilai_angka
        self.grade = self._konversi_grade(nilai_angka)
    
    def _konversi_grade(self, nilai):
        """Konversi nilai angka ke grade"""
        if nilai >= 85:
            return 'A'
        elif nilai >= 75:
            return 'B'
        elif nilai >= 65:
            return 'C'
        elif nilai >= 55:
            return 'D'
        else:
            return 'E'
    
    def get_ipk_matkul(self):
        """Hitung IPK untuk mata kuliah ini"""
        bobot = {
            'A': 4.0,
            'B': 3.0,
            'C': 2.0,
            'D': 1.0,
            'E': 0.0
        }
        if self.grade:
            return bobot.get(self.grade, 0.0) * self.sks
        return 0.0
    
    def __str__(self):
        status = f" - Nilai: {self.nilai} ({self.grade})" if self.nilai else " - Belum ada nilai"
        return f"{self.kode} - {self.nama} ({self.sks} SKS){status}"


class ManajemenKuliah:
    """Kelas untuk mengelola daftar mata kuliah mahasiswa"""
    
    def __init__(self, nama_mahasiswa, npm):
        self.nama_mahasiswa = nama_mahasiswa
        self.npm = npm
        self.mata_kuliah = []
    
    def tambah_matkul(self, matkul):
        """Tambah mata kuliah ke daftar"""
        self.mata_kuliah.append(matkul)
        print(f"✓ Mata kuliah '{matkul.nama}' berhasil ditambahkan")
    
    def hapus_matkul(self, kode_matkul):
        """Hapus mata kuliah berdasarkan kode"""
        for i, matkul in enumerate(self.mata_kuliah):
            if matkul.kode == kode_matkul:
                removed = self.mata_kuliah.pop(i)
                print(f"✓ Mata kuliah '{removed.nama}' berhasil dihapus")
                return True
        print(f"✗ Mata kuliah dengan kode {kode_matkul} tidak ditemukan")
        return False
    
    def hitung_total_sks(self):
        """Hitung total SKS yang diambil"""
        return sum(mk.sks for mk in self.mata_kuliah)
    
    def hitung_ipk(self):
        """Hitung Indeks Prestasi Kumulatif"""
        total_bobot = sum(mk.get_ipk_matkul() for mk in self.mata_kuliah)
        total_sks = self.hitung_total_sks()
        
        if total_sks == 0:
            return 0.0
        
        return total_bobot / total_sks
    
    def tampilkan_ringkasan(self):
        """Tampilkan ringkasan prestasi akademik"""
        print("\n" + "="*60)
        print(f"RINGKASAN AKADEMIK MAHASISWA")
        print("="*60)
        print(f"Nama: {self.nama_mahasiswa}")
        print(f"NPM: {self.npm}")
        print(f"Total SKS: {self.hitung_total_sks()}")
        print(f"IPK: {self.hitung_ipk():.2f}")
        print(f"Jumlah Mata Kuliah: {len(self.mata_kuliah)}")
        print("-"*60)
        print("DAFTAR MATA KULIAH:")
        for mk in self.mata_kuliah:
            print(f"  {mk}")
        print("="*60 + "\n")
