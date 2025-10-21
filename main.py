# Latihan Minggu 9 - OOP Dasar
# Nama: [Muhamad Rifky Hafan]
# Keterangan: Latihan membuat kelas Dosen, Ruang, dan KelasKuliah dengan validasi sederhana

# ==========================
# Kelas Dosen
# ==========================
class Dosen:
    def __init__(self, nidn, nama):
        # Validasi sederhana tanpa raise error agar mudah dipahami
        if len(nidn) != 10:
            print("NIDN harus terdiri dari 10 digit angka.")
        elif not nidn.isdigit():
            print("NIDN hanya boleh angka.")
        else:
            self.nidn = nidn

        self.nama = nama  # tetap disimpan walau nidn salah biar tidak error

    def info(self):
        # Menampilkan informasi dosen
        print("Dosen:", self.nama, "-", getattr(self, 'nidn', 'NIDN tidak valid'))


# ==========================
# Kelas Ruang
# ==========================
class Ruang:
    def __init__(self, kode, kapasitas):
        self.kode = kode
        self.kapasitas = kapasitas  # kapasitas bisa diisi bebas, tanpa validasi


# ==========================
# Kelas KelasKuliah
# ==========================
class KelasKuliah:
    def __init__(self, kode_kelas, ruang):
        self.kode_kelas = kode_kelas
        self.ruang = ruang
        self.daftar_mhs = []  # menampung nama mahasiswa

    def tambah_mahasiswa(self, nama):
        # Mengecek kapasitas ruang
        if len(self.daftar_mhs) >= self.ruang.kapasitas:
            print("Kelas", self.kode_kelas, "sudah penuh! Tidak bisa menambah:", nama)
        else:
            self.daftar_mhs.append(nama)
            print("Mahasiswa", nama, "berhasil ditambahkan ke kelas", self.kode_kelas)

    def tampilkan_semua(self):
        print("\n--- Daftar Mahasiswa di kelas", self.kode_kelas, "---")
        if len(self.daftar_mhs) == 0:
            print("Belum ada mahasiswa yang terdaftar.")
        else:
            for i in range(len(self.daftar_mhs)):
                print(f"{i+1}. {self.daftar_mhs[i]}")

    def tampilkan_huruf_DE(self):
        print("\nMahasiswa dengan huruf awal D atau E:")
        for nama in self.daftar_mhs:
            if nama[0].upper() == "D" or nama[0].upper() == "E":
                print("-", nama)


# ==========================
# Bagian utama program
# ==========================

print("=== Data Dosen ===")
d1 = Dosen("1234567890", "Triyono")
d2 = Dosen("1112223334", "Nurhayati")
d3 = Dosen("2223334445", "Bagus Santoso")
d4 = Dosen("3334445556", "Ratna Dewi")

# Menampilkan informasi dosen
d1.info()
d2.info()
d3.info()
d4.info()

print("\n=== Data Ruang dan Kelas ===")
ruangA = Ruang("R101", 29)
kelas_ti = KelasKuliah("TI-23A5", ruangA)

# ==========================
# Daftar nama mahasiswa baru
# ==========================
list_mhs = [
    "Alya", "Edo", "Bella", "Rian", "Fahmi", "Dewi", "Tito", "Rizka",
    "Lutfi", "Naufal", "Dinda", "Kezia", "Dimas", "Rafi", "Aisyah", "Dira",
    "Putra", "Gilang", "Farah", "Rania", "Adnan", "Bintang", "Fadhil", "Nabila",
    "Nisa", "Nafisah", "Rehan", "Rafa", "Dewantara"
]

# Menambahkan beberapa nama lagi untuk menguji batas kapasitas
list_mhs.append("Bayu")
list_mhs.append("Citra")


# Menambahkan ke kelas
for nama in list_mhs:
    kelas_ti.tambah_mahasiswa(nama)

# Tampilkan hasil akhir
kelas_ti.tampilkan_semua()
kelas_ti.tampilkan_huruf_DE()
