"""
Modul untuk manajemen jadwal kuliah dan tugas
"""

class Tugas:
    """Kelas untuk merepresentasikan tugas/PR"""
    
    def __init__(self, nama_tugas, mata_kuliah, deadline):
        self.nama_tugas = nama_tugas
        self.mata_kuliah = mata_kuliah
        self.deadline = deadline
        self.status = "Belum Dikerjakan"  # Belum Dikerjakan, Selesai, Terkumpul
        self.nilai = None
    
    def selesaikan(self):
        """Tandai tugas sebagai selesai"""
        self.status = "Selesai"
        print(f"✓ Tugas '{self.nama_tugas}' ditandai sebagai selesai")
    
    def terkumpul(self):
        """Tandai tugas sebagai terkumpul"""
        self.status = "Terkumpul"
        print(f"✓ Tugas '{self.nama_tugas}' telah dikumpulkan")
    
    def set_nilai(self, nilai):
        """Set nilai untuk tugas"""
        self.nilai = nilai
        print(f"✓ Nilai tugas '{self.nama_tugas}': {nilai}")
    
    def __str__(self):
        return f"{self.nama_tugas} ({self.mata_kuliah}) - Deadline: {self.deadline} - Status: {self.status}"


class JadwalKuliah:
    """Kelas untuk mengelola jadwal kuliah mingguan"""
    
    def __init__(self):
        self.jadwal = {}  # Format: {hari: [(jam, mata_kuliah, ruangan), ...]}
        self.hari_valid = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu"]
    
    def tambah_jadwal(self, hari, jam, mata_kuliah, ruangan=None):
        """Tambah jadwal kuliah"""
        if hari not in self.hari_valid:
            print(f"✗ Hari tidak valid. Pilih dari: {', '.join(self.hari_valid)}")
            return False
        
        if hari not in self.jadwal:
            self.jadwal[hari] = []
        
        self.jadwal[hari].append({
            'jam': jam,
            'mata_kuliah': mata_kuliah,
            'ruangan': ruangan
        })
        print(f"✓ Jadwal '{mata_kuliah}' pada {hari} pukul {jam} berhasil ditambahkan")
        return True
    
    def hapus_jadwal(self, hari, jam):
        """Hapus jadwal berdasarkan hari dan jam"""
        if hari not in self.jadwal:
            print(f"✗ Tidak ada jadwal pada hari {hari}")
            return False
        
        for i, jd in enumerate(self.jadwal[hari]):
            if jd['jam'] == jam:
                removed = self.jadwal[hari].pop(i)
                print(f"✓ Jadwal '{removed['mata_kuliah']}' pada {hari} pukul {jam} dihapus")
                return True
        
        print(f"✗ Tidak ada jadwal pada {hari} pukul {jam}")
        return False
    
    def tampilkan_jadwal(self, hari=None):
        """Tampilkan jadwal kuliah"""
        print("\n" + "="*60)
        print("JADWAL KULIAH")
        print("="*60)
        
        if hari:
            days_to_show = [hari] if hari in self.hari_valid else []
        else:
            days_to_show = self.hari_valid
        
        for day in days_to_show:
            if day in self.jadwal and self.jadwal[day]:
                print(f"\n{day}:")
                sorted_jadwal = sorted(self.jadwal[day], key=lambda x: x['jam'])
                for jd in sorted_jadwal:
                    ruang = f" - {jd['ruangan']}" if jd['ruangan'] else ""
                    print(f"  {jd['jam']} - {jd['mata_kuliah']}{ruang}")
        
        print("="*60 + "\n")


class ManajemenTugas:
    """Kelas untuk mengelola daftar tugas"""
    
    def __init__(self):
        self.tugas_list = []
    
    def tambah_tugas(self, tugas):
        """Tambah tugas baru"""
        self.tugas_list.append(tugas)
        print(f"✓ Tugas '{tugas.nama_tugas}' berhasil ditambahkan")
    
    def get_tugas_belum_selesai(self):
        """Dapatkan daftar tugas yang belum selesai"""
        return [t for t in self.tugas_list if t.status != "Terkumpul"]
    
    def get_tugas_mendekati_deadline(self, hari=3):
        """Dapatkan tugas yang mendekati deadline (dalam n hari)"""
        # Implementasi sederhana - bisa dikembangkan dengan datetime
        return self.get_tugas_belum_selesai()
    
    def tampilkan_semua_tugas(self):
        """Tampilkan semua tugas"""
        print("\n" + "="*60)
        print("DAFTAR TUGAS")
        print("="*60)
        
        if not self.tugas_list:
            print("Tidak ada tugas")
        else:
            for i, tugas in enumerate(self.tugas_list, 1):
                status_icon = "✓" if tugas.status == "Terkumpul" else "○"
                print(f"{i}. [{status_icon}] {tugas}")
        
        print("="*60 + "\n")
