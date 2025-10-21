#  Latihan Dasar OOP– Pemrograman Python

Repository ini berisi hasil latihan saya pada mata kuliah **Pemrograman Python** yang dibimbing oleh **Bapak Triyono, S.Kom** dari **Program Studi Teknik Informatika – Universitas Duta Bangsa (UDB)**.  
Program ini dibuat menggunakan **konsep OOP (Object-Oriented Programming)** sesuai dengan materi pada pertemuan minggu ke-9.

---

##  Deskripsi Program

Program ini terdiri dari tiga kelas utama yaitu: `Dosen`, `Ruang`, dan `KelasKuliah`.  
Setiap kelas memiliki fungsi dan atribut yang saling berhubungan satu sama lain.

---

### 1️.  Kelas `Dosen`

Kelas ini digunakan untuk menyimpan data dosen pengampu mata kuliah.

**Atribut:**
- `nidn` → Nomor Induk Dosen Nasional (harus 10 digit angka)
- `nama` → Nama lengkap dosen

**Validasi:**
- Jika `nidn` bukan angka atau panjangnya bukan 10 digit, maka program akan menampilkan pesan kesalahan.

**Method:**
- `info()` → Menampilkan informasi dosen dalam format:


---

### 2️.  Kelas `Ruang`

Kelas ini digunakan untuk menyimpan data ruang kelas.

**Atribut:**
- `kode` → Kode ruang (contoh: R101)
- `kapasitas` → Jumlah maksimum mahasiswa yang bisa ditampung di ruang tersebut

---

### 3️.  Kelas `KelasKuliah`

Kelas ini menghubungkan antara ruang kuliah dan daftar mahasiswa.

**Atribut:**
- `kode_kelas` → Kode kelas (contoh: TI-23A5)
- `ruang` → Objek dari kelas `Ruang`
- `daftar_mhs` → List yang berisi nama-nama mahasiswa yang terdaftar

**Method:**
- `tambah_mahasiswa(nama)`  
Menambahkan mahasiswa baru ke dalam kelas jika kapasitas belum penuh.
- `tampilkan_semua()`  
Menampilkan seluruh mahasiswa yang terdaftar di kelas.
- `tampilkan_huruf_DE()`  
Menampilkan mahasiswa yang namanya berawalan huruf **D** atau **E**.

---

##  Alur Program

1. **Membuat objek dosen**
 ```python
 d1 = Dosen("1234567890", "Triyono")
 d2 = Dosen("1112223334", "Nurhayati")
 d3 = Dosen("2223334445", "Bagus Santoso")
 d4 = Dosen("3334445556", "Ratna Dewi")
 ```
2. **Membuat ruang dan kelas kuliah**
```python
Copy code
ruangA = Ruang("R101", 29)
kelas_ti = KelasKuliah("TI-23A5", ruangA)
```
3. **Menambahkan daftar mahasiswa**

```python
list_mhs = [
    "Alya", "Edo", "Bella", "Rian", "Fahmi", "Dewi", "Tito", "Rizka",
    "Lutfi", "Naufal", "Dinda", "Kezia", "Dimas", "Rafi", "Aisyah", "Dira",
    "Putra", "Gilang", "Farah", "Rania", "Adnan", "Bintang", "Fadhil", "Nabila",
    "Nisa", "Nafisah", "Rehan", "Rafa", "Dewantara"
]

# Tambahan untuk uji batas kapasitas
list_mhs.append("Bayu")
list_mhs.append("Citra")
```
4. **Menjalankan penambahan mahasiswa ke kelas**
```
for nama in list_mhs:
    kelas_ti.tambah_mahasiswa(nama)
```
5. **Menampilkan hasil akhir**

```python
kelas_ti.tampilkan_semua()
kelas_ti.tampilkan_huruf_DE()
```

 **Contoh Output Program**

```
=== Data Dosen ===
Dosen: Triyono - 1234567890
Dosen: Nurhayati - 1112223334
Dosen: Bagus Santoso - 2223334445
Dosen: Ratna Dewi - 3334445556

=== Data Ruang dan Kelas ===
Mahasiswa Alya berhasil ditambahkan ke kelas TI-23A5
Mahasiswa Edo berhasil ditambahkan ke kelas TI-23A5
...
Mahasiswa Dewantara berhasil ditambahkan ke kelas TI-23A5
Kelas TI-23A5 sudah penuh! Tidak bisa menambah: Bayu
Kelas TI-23A5 sudah penuh! Tidak bisa menambah: Citra

--- Daftar Mahasiswa di kelas TI-23A5 ---
1. Alya
2. Edo
3. Bella
4. Rian
...
29. Dewantara

Mahasiswa dengan huruf awal D atau E:
- Dewi
- Dinda
- Dimas
- Dira
- Dewantara
- Edo
```

### Konsep Pemrograman yang Digunakan
- Object-Oriented Programming (OOP)

- Validasi Input

- List dan Perulangan (for)

- Kondisi (if)

- Boundary Test (Uji Batas Kapasitas)

- Pencarian Berdasarkan Huruf Awal
