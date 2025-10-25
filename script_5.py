
# 6. Create comprehensive README
readme = """# 🏥 Hospital Management System - Database Project
**Praktikum 2: SQL dan DML**

Project ini merupakan implementasi lengkap dari praktikum database rumah sakit menggunakan MySQL/MariaDB dengan interface Python.

---

## 📋 Deskripsi Project

Project ini mengimplementasikan sistem manajemen rumah sakit dengan 6 tabel utama:
- **pasien** - Data pasien
- **dokter** - Data dokter
- **administrator** - Data admin
- **pasien_dokter** - Relasi pemeriksaan pasien oleh dokter
- **dokter_admin** - Relasi dokter dengan administrator
- **daftar** - Data pendaftaran pasien

---

## 🗂️ Struktur File Project

```
hospital-management-system/
│
├── 01_database_schema.sql      # Schema database (CREATE TABLE)
├── 02_sample_data.sql          # Sample data (INSERT)
├── 03_dml_queries.sql          # Contoh query DML lengkap
├── hospital_db_manager.py      # Python database manager
├── requirements.txt            # Python dependencies
└── README.md                   # Dokumentasi (file ini)
```

---

## 🚀 Cara Instalasi & Setup

### 1. Install XAMPP
1. Download XAMPP dari: https://www.apachefriends.org/
2. Install XAMPP
3. Jalankan XAMPP Control Panel
4. Start service **Apache** dan **MySQL**

### 2. Setup Database

#### Opsi A: Menggunakan phpMyAdmin (GUI)
1. Buka browser, akses: `http://localhost/phpmyadmin`
2. Klik tab **SQL**
3. Copy-paste isi file `01_database_schema.sql`
4. Klik **Go**
5. Ulangi untuk file `02_sample_data.sql`

#### Opsi B: Menggunakan Command Line
```bash
# Masuk ke MySQL
mysql -u root -p

# Jalankan file SQL
source 01_database_schema.sql;
source 02_sample_data.sql;
```

#### Opsi C: Menggunakan Python Manager
```bash
# Install dependencies terlebih dahulu
pip install mysql-connector-python

# Jalankan program
python hospital_db_manager.py

# Pilih menu 1 untuk setup database
```

### 3. Install Python Dependencies
```bash
# Buat virtual environment (opsional tapi direkomendasikan)
python -m venv venv

# Aktivasi virtual environment
# Windows PowerShell:
venv\\Scripts\\Activate.ps1
# Windows CMD:
venv\\Scripts\\activate.bat
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

---

## 💻 Cara Menggunakan

### 1. Menggunakan Python Manager (Recommended)

```bash
python hospital_db_manager.py
```

**Menu yang tersedia:**
- Setup Database (otomatis menjalankan SQL files)
- Demo Operasi Database (menampilkan contoh query)
- CRUD operations (Create, Read, Update, Delete)
- Query kompleks (JOIN, GROUP BY, dll)

### 2. Menggunakan phpMyAdmin

1. Akses `http://localhost/phpmyadmin`
2. Pilih database `rumahsakit`
3. Klik tab **SQL**
4. Copy-paste query dari file `03_dml_queries.sql`
5. Jalankan query yang diinginkan

### 3. Menggunakan MySQL CLI

```bash
# Login ke MySQL
mysql -u root -p

# Pilih database
USE rumahsakit;

# Jalankan query manual atau dari file
source 03_dml_queries.sql;
```

---

## 📊 Database Schema

### Entity Relationship Diagram (ERD)

```
┌─────────────┐         ┌──────────────┐         ┌─────────────┐
│   PASIEN    │────┬────│ PASIEN_DOKTER│────┬────│   DOKTER    │
└─────────────┘    │    └──────────────┘    │    └─────────────┘
       │           │                         │           │
       │           │                         │           │
       ▼           │                         │           ▼
┌─────────────┐    │                         │    ┌──────────────┐
│   DAFTAR    │◄───┘                         └───►│ DOKTER_ADMIN │
└─────────────┘                                   └──────────────┘
       │                                                 │
       │                                                 │
       ▼                                                 ▼
┌──────────────┐                                  ┌──────────────┐
│ADMINISTRATOR │◄─────────────────────────────────│ADMINISTRATOR │
└──────────────┘                                  └──────────────┘
```

### Tabel Structure

**1. pasien**
- id_pasien (PK)
- nama_pasien
- alamat_pasien
- jenis_kelamin
- penyakit
- no_hp

**2. dokter**
- id_dokter (PK)
- nama_dokter
- alamat_dokter
- tanggal_lahir
- no_hp
- spesialis
- waktu_kerja

**3. administrator**
- id_admin (PK)
- nama_admin
- waktu_jaga

**4. pasien_dokter**
- id (PK)
- id_dokter (FK)
- id_pasien (FK)
- waktu_periksa
- resep

**5. dokter_admin**
- id_data (PK)
- id_dokter (FK)
- id_admin (FK)

**6. daftar**
- id_daftar (PK)
- id_pasien (FK)
- id_admin (FK)

---

## 📖 Contoh Query DML

File `03_dml_queries.sql` berisi contoh lengkap untuk:

### A. SELECT Dasar
```sql
SELECT * FROM pasien;
SELECT * FROM dokter;
```

### B. SELECT dengan WHERE
```sql
SELECT * FROM pasien WHERE jenis_kelamin = 'P';
SELECT * FROM dokter WHERE spesialis = 'Umum';
```

### C. SELECT JOIN
```sql
SELECT p.nama_pasien, d.nama_dokter, pd.waktu_periksa
FROM pasien_dokter pd
JOIN pasien p ON pd.id_pasien = p.id_pasien
JOIN dokter d ON pd.id_dokter = d.id_dokter;
```

### D. Fungsi Agregat
```sql
SELECT COUNT(*) AS total_pasien FROM pasien;
SELECT spesialis, COUNT(*) AS jumlah 
FROM dokter GROUP BY spesialis;
```

### E. String Functions
```sql
SELECT UPPER(nama_pasien) FROM pasien;
SELECT CONCAT(nama_dokter, ' - ', spesialis) FROM dokter;
```

### F. BETWEEN
```sql
SELECT * FROM pasien WHERE id_pasien BETWEEN 3 AND 6;
```

### G. LIKE (Pattern Matching)
```sql
SELECT * FROM pasien WHERE nama_pasien LIKE '%Siti%';
SELECT * FROM pasien WHERE alamat_pasien LIKE '%Jakarta%';
```

### H. ORDER BY
```sql
SELECT * FROM pasien ORDER BY nama_pasien ASC;
SELECT * FROM dokter ORDER BY tanggal_lahir DESC;
```

### I. GROUP BY
```sql
SELECT jenis_kelamin, COUNT(*) 
FROM pasien GROUP BY jenis_kelamin;
```

### J. UPDATE
```sql
UPDATE pasien SET no_hp = '081999888777' WHERE id_pasien = 1;
```

### K. DELETE
```sql
DELETE FROM daftar WHERE id_daftar = 8;
```

---

## 🎯 Fitur Python Manager

### CRUD Operations
- ✅ Create (INSERT) - Tambah data pasien/dokter
- ✅ Read (SELECT) - Lihat semua data
- ✅ Update - Ubah data pasien
- ✅ Delete - Hapus data

### Query Kompleks
- ✅ JOIN antar tabel
- ✅ GROUP BY dengan agregasi
- ✅ LIKE untuk pencarian
- ✅ Statistik dan laporan

### Fitur Tambahan
- ✅ Auto-execute SQL files
- ✅ Formatted table output
- ✅ Error handling
- ✅ Interactive menu

---

## 🔧 Troubleshooting

### Error: "Can't connect to MySQL server"
**Solusi:**
1. Pastikan XAMPP MySQL sudah running
2. Check di XAMPP Control Panel
3. Cek username/password di `hospital_db_manager.py`

### Error: "Database 'rumahsakit' doesn't exist"
**Solusi:**
1. Jalankan `01_database_schema.sql` terlebih dahulu
2. Atau gunakan menu Setup Database di Python manager

### Error: "ModuleNotFoundError: No module named 'mysql'"
**Solusi:**
```bash
pip install mysql-connector-python
```

### Error: "Foreign key constraint fails"
**Solusi:**
- Pastikan data parent (pasien, dokter, admin) sudah ada sebelum insert data child
- Atau jalankan `02_sample_data.sql` yang sudah urut dengan benar

---

## 📚 Referensi

### SQL Documentation
- MySQL Official Docs: https://dev.mysql.com/doc/
- W3Schools SQL: https://www.w3schools.com/sql/
- SQL Tutorial: https://www.sqltutorial.org/

### Python MySQL
- mysql-connector-python: https://dev.mysql.com/doc/connector-python/en/
- PyMySQL: https://pymysql.readthedocs.io/

---

## 👨‍💻 Development

### Menjalankan Query Custom
```python
from hospital_db_manager import HospitalDatabaseManager

db = HospitalDatabaseManager()
db.connect()

# Query SELECT
result = db.execute_read_query("SELECT * FROM pasien WHERE penyakit = 'Diabetes'")
print(result)

# Query INSERT/UPDATE/DELETE
db.execute_query("UPDATE pasien SET no_hp = '08123456789' WHERE id_pasien = 1")

db.disconnect()
```

### Extend Functionality
Tambahkan method baru di class `HospitalDatabaseManager` untuk fitur tambahan:
- Laporan bulanan
- Export ke CSV
- Import data dari Excel
- Dashboard statistik

---

## 📝 Catatan Penting

1. **Backup Database**: Selalu backup sebelum menjalankan UPDATE/DELETE
2. **Foreign Key**: Hati-hati saat delete data parent, akan cascade ke child
3. **Data Validation**: Python manager melakukan validasi dasar, tambahkan sesuai kebutuhan
4. **Security**: Untuk production, gunakan prepared statements dan enkripsi password

---

## 📄 License

Project ini dibuat untuk keperluan pembelajaran Praktikum 2 - SQL dan DML.
Free to use untuk tujuan edukasi.

---

## 📞 Support

Jika ada pertanyaan atau masalah:
1. Baca dokumentasi dengan teliti
2. Check troubleshooting section
3. Review file SQL dan Python code
4. Konsultasi dengan dosen/asisten praktikum

---

**Happy Coding! 🚀**

*Last Updated: October 2025*
"""

with open('README.md', 'w', encoding='utf-8') as f:
    f.write(readme)

print("✓ Created: README.md")
