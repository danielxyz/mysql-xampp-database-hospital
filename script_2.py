
# 3. Create DML Queries SQL file
dml_queries = """-- ================================================
-- DML QUERIES: Hospital Management System
-- Project: Praktikum 2 - SQL dan DML
-- ================================================

USE rumahsakit;

-- ================================================
-- A. SELECT - Menampilkan semua data
-- ================================================

-- 1. Menampilkan semua data pasien
SELECT * FROM pasien;

-- 2. Menampilkan semua data dokter
SELECT * FROM dokter;

-- 3. Menampilkan semua data administrator
SELECT * FROM administrator;


-- ================================================
-- B. SELECT BERSYARAT - Query dengan kondisi WHERE
-- ================================================

-- 1. Menampilkan pasien dengan jenis kelamin perempuan
SELECT * FROM pasien 
WHERE jenis_kelamin = 'P';

-- 2. Menampilkan dokter dengan spesialis 'Umum'
SELECT * FROM dokter 
WHERE spesialis = 'Umum';

-- 3. Menampilkan pasien yang menderita Diabetes
SELECT * FROM pasien 
WHERE penyakit = 'Diabetes';

-- 4. Menampilkan dokter yang lahir setelah tahun 1980
SELECT * FROM dokter 
WHERE tanggal_lahir > '1980-01-01';


-- ================================================
-- C. SELECT JOIN - Menggabungkan antar tabel
-- ================================================

-- 1. JOIN: Menampilkan data pendaftaran pasien dengan nama admin
SELECT 
    d.id_daftar,
    p.nama_pasien,
    p.penyakit,
    a.nama_admin,
    a.waktu_jaga
FROM daftar d
INNER JOIN pasien p ON d.id_pasien = p.id_pasien
INNER JOIN administrator a ON d.id_admin = a.id_admin;

-- 2. JOIN: Menampilkan data pemeriksaan pasien dengan dokter
SELECT 
    pd.id,
    p.nama_pasien,
    p.penyakit,
    d.nama_dokter,
    d.spesialis,
    pd.waktu_periksa,
    pd.resep
FROM pasien_dokter pd
INNER JOIN pasien p ON pd.id_pasien = p.id_pasien
INNER JOIN dokter d ON pd.id_dokter = d.id_dokter;

-- 3. JOIN: Menampilkan hubungan dokter dengan administrator
SELECT 
    da.id_data,
    d.nama_dokter,
    d.spesialis,
    a.nama_admin,
    a.waktu_jaga
FROM dokter_admin da
INNER JOIN dokter d ON da.id_dokter = d.id_dokter
INNER JOIN administrator a ON da.id_admin = a.id_admin;

-- 4. MULTIPLE JOIN: Menampilkan data lengkap pemeriksaan
SELECT 
    p.nama_pasien,
    p.jenis_kelamin,
    p.penyakit,
    dok.nama_dokter,
    dok.spesialis,
    pd.waktu_periksa,
    pd.resep,
    adm.nama_admin
FROM pasien_dokter pd
INNER JOIN pasien p ON pd.id_pasien = p.id_pasien
INNER JOIN dokter dok ON pd.id_dokter = dok.id_dokter
INNER JOIN daftar d ON p.id_pasien = d.id_pasien
INNER JOIN administrator adm ON d.id_admin = adm.id_admin;


-- ================================================
-- D. SELECT FUNGSI MATEMATIKA
-- ================================================

-- 1. Menghitung jumlah total pasien
SELECT COUNT(*) AS total_pasien FROM pasien;

-- 2. Menghitung jumlah pasien berdasarkan jenis kelamin
SELECT 
    jenis_kelamin,
    COUNT(*) AS jumlah
FROM pasien
GROUP BY jenis_kelamin;

-- 3. Menghitung jumlah dokter berdasarkan spesialis
SELECT 
    spesialis,
    COUNT(*) AS jumlah_dokter
FROM dokter
GROUP BY spesialis;

-- 4. Menghitung rata-rata umur dokter (dalam tahun)
SELECT 
    AVG(YEAR(CURDATE()) - YEAR(tanggal_lahir)) AS rata_rata_umur
FROM dokter;

-- 5. Menghitung total pemeriksaan per dokter
SELECT 
    d.nama_dokter,
    COUNT(pd.id) AS total_pemeriksaan
FROM dokter d
LEFT JOIN pasien_dokter pd ON d.id_dokter = pd.id_dokter
GROUP BY d.id_dokter, d.nama_dokter;


-- ================================================
-- E. SELECT FUNGSI STRING
-- ================================================

-- 1. Mengubah nama pasien menjadi UPPERCASE
SELECT 
    id_pasien,
    UPPER(nama_pasien) AS nama_uppercase,
    alamat_pasien
FROM pasien;

-- 2. Mengubah nama dokter menjadi LOWERCASE
SELECT 
    id_dokter,
    LOWER(nama_dokter) AS nama_lowercase,
    spesialis
FROM dokter;

-- 3. Menampilkan panjang karakter nama pasien
SELECT 
    nama_pasien,
    LENGTH(nama_pasien) AS panjang_nama
FROM pasien;

-- 4. Mengambil 10 karakter pertama dari alamat
SELECT 
    nama_pasien,
    LEFT(alamat_pasien, 10) AS alamat_singkat
FROM pasien;

-- 5. Menggabungkan (CONCAT) nama dengan spesialis dokter
SELECT 
    CONCAT(nama_dokter, ' - ', spesialis) AS dokter_spesialis
FROM dokter;


-- ================================================
-- F. SELECT BETWEEN - Range nilai
-- ================================================

-- 1. Menampilkan pasien dengan id antara 3 dan 6
SELECT * FROM pasien 
WHERE id_pasien BETWEEN 3 AND 6;

-- 2. Menampilkan dokter yang lahir antara tahun 1975 dan 1980
SELECT 
    nama_dokter,
    tanggal_lahir,
    spesialis
FROM dokter
WHERE tanggal_lahir BETWEEN '1975-01-01' AND '1980-12-31';

-- 3. Menampilkan pemeriksaan dalam rentang tanggal tertentu
SELECT 
    pd.id,
    p.nama_pasien,
    d.nama_dokter,
    pd.waktu_periksa
FROM pasien_dokter pd
INNER JOIN pasien p ON pd.id_pasien = p.id_pasien
INNER JOIN dokter d ON pd.id_dokter = d.id_dokter
WHERE pd.waktu_periksa BETWEEN '2025-10-20' AND '2025-10-22';


-- ================================================
-- G. SELECT LIKE - Pencarian pattern
-- ================================================

-- 1. Mencari pasien dengan nama yang mengandung 'Siti'
SELECT * FROM pasien 
WHERE nama_pasien LIKE '%Siti%';

-- 2. Mencari dokter dengan nama yang diawali 'Dr.'
SELECT * FROM dokter 
WHERE nama_dokter LIKE 'Dr.%';

-- 3. Mencari pasien dengan alamat di 'Jakarta'
SELECT * FROM pasien 
WHERE alamat_pasien LIKE '%Jakarta%';

-- 4. Mencari penyakit yang mengandung kata 'Demam'
SELECT * FROM pasien 
WHERE penyakit LIKE '%Demam%';

-- 5. Mencari resep yang mengandung 'Istirahat'
SELECT 
    p.nama_pasien,
    d.nama_dokter,
    pd.resep
FROM pasien_dokter pd
INNER JOIN pasien p ON pd.id_pasien = p.id_pasien
INNER JOIN dokter d ON pd.id_dokter = d.id_dokter
WHERE pd.resep LIKE '%Istirahat%';


-- ================================================
-- H. SELECT ORDER BY - Mengurutkan data
-- ================================================

-- 1. Menampilkan pasien diurutkan berdasarkan nama (A-Z)
SELECT * FROM pasien 
ORDER BY nama_pasien ASC;

-- 2. Menampilkan dokter diurutkan berdasarkan tanggal lahir (terbaru)
SELECT * FROM dokter 
ORDER BY tanggal_lahir DESC;

-- 3. Menampilkan pasien diurutkan berdasarkan jenis kelamin dan nama
SELECT * FROM pasien 
ORDER BY jenis_kelamin, nama_pasien;

-- 4. Menampilkan pemeriksaan diurutkan berdasarkan tanggal (terbaru)
SELECT 
    p.nama_pasien,
    d.nama_dokter,
    pd.waktu_periksa,
    pd.resep
FROM pasien_dokter pd
INNER JOIN pasien p ON pd.id_pasien = p.id_pasien
INNER JOIN dokter d ON pd.id_dokter = d.id_dokter
ORDER BY pd.waktu_periksa DESC;


-- ================================================
-- I. SELECT GROUP BY - Mengelompokkan data
-- ================================================

-- 1. Mengelompokkan pasien berdasarkan jenis kelamin
SELECT 
    jenis_kelamin,
    COUNT(*) AS jumlah_pasien
FROM pasien
GROUP BY jenis_kelamin;

-- 2. Mengelompokkan dokter berdasarkan spesialis
SELECT 
    spesialis,
    COUNT(*) AS jumlah_dokter
FROM dokter
GROUP BY spesialis;

-- 3. Mengelompokkan pemeriksaan berdasarkan dokter
SELECT 
    d.nama_dokter,
    COUNT(pd.id) AS total_pemeriksaan
FROM dokter d
LEFT JOIN pasien_dokter pd ON d.id_dokter = pd.id_dokter
GROUP BY d.id_dokter, d.nama_dokter;

-- 4. Mengelompokkan pendaftaran berdasarkan administrator
SELECT 
    a.nama_admin,
    COUNT(df.id_daftar) AS total_pendaftaran
FROM administrator a
LEFT JOIN daftar df ON a.id_admin = df.id_admin
GROUP BY a.id_admin, a.nama_admin;

-- 5. GROUP BY dengan HAVING - Filter setelah grouping
SELECT 
    d.nama_dokter,
    COUNT(pd.id) AS total_pemeriksaan
FROM dokter d
LEFT JOIN pasien_dokter pd ON d.id_dokter = pd.id_dokter
GROUP BY d.id_dokter, d.nama_dokter
HAVING COUNT(pd.id) > 1;


-- ================================================
-- J. UPDATE - Mengubah data
-- ================================================

-- 1. Mengubah nomor HP pasien tertentu
UPDATE pasien 
SET no_hp = '081999888777' 
WHERE id_pasien = 1;

-- 2. Mengubah waktu jaga administrator
UPDATE administrator 
SET waktu_jaga = 'Senin-Jumat 07:00-15:00' 
WHERE id_admin = 1;

-- 3. Mengubah spesialis dokter
UPDATE dokter 
SET spesialis = 'Penyakit Dalam' 
WHERE id_dokter = 1;

-- 4. Mengubah alamat pasien berdasarkan kondisi
UPDATE pasien 
SET alamat_pasien = 'Jl. Baru No. 100, Jakarta' 
WHERE id_pasien = 1 AND jenis_kelamin = 'L';

-- 5. Mengubah resep pemeriksaan
UPDATE pasien_dokter 
SET resep = 'Paracetamol 3x1, Vitamin C, Istirahat total' 
WHERE id = 1;


-- ================================================
-- K. DELETE - Menghapus data
-- ================================================

-- CATATAN: Hati-hati saat menggunakan DELETE!
-- Sebaiknya gunakan WHERE untuk menghindari penghapusan semua data

-- 1. Menghapus satu data pendaftaran
DELETE FROM daftar 
WHERE id_daftar = 8;

-- 2. Menghapus data pemeriksaan tertentu
DELETE FROM pasien_dokter 
WHERE id = 8;

-- 3. Menghapus data hubungan dokter-admin tertentu
DELETE FROM dokter_admin 
WHERE id_data = 7;

-- 4. Menghapus pasien tertentu (akan cascade ke tabel terkait)
-- DELETE FROM pasien WHERE id_pasien = 8;

-- 5. Menghapus data berdasarkan kondisi
-- DELETE FROM pasien_dokter WHERE waktu_periksa < '2025-10-20';


-- ================================================
-- L. QUERY TAMBAHAN - Advanced Queries
-- ================================================

-- 1. Subquery: Mencari pasien yang diperiksa dokter spesialis 'Umum'
SELECT * FROM pasien
WHERE id_pasien IN (
    SELECT id_pasien FROM pasien_dokter
    WHERE id_dokter IN (
        SELECT id_dokter FROM dokter
        WHERE spesialis = 'Umum'
    )
);

-- 2. UNION: Menggabungkan nama pasien dan dokter
SELECT nama_pasien AS nama, 'Pasien' AS tipe FROM pasien
UNION
SELECT nama_dokter AS nama, 'Dokter' AS tipe FROM dokter;

-- 3. CASE: Kategorisasi pasien berdasarkan jenis kelamin
SELECT 
    nama_pasien,
    CASE 
        WHEN jenis_kelamin = 'L' THEN 'Laki-laki'
        WHEN jenis_kelamin = 'P' THEN 'Perempuan'
        ELSE 'Tidak Diketahui'
    END AS kategori_kelamin,
    penyakit
FROM pasien;

-- 4. Nested Query dengan JOIN
SELECT 
    p.nama_pasien,
    p.penyakit,
    (SELECT COUNT(*) FROM pasien_dokter pd WHERE pd.id_pasien = p.id_pasien) AS jumlah_pemeriksaan
FROM pasien p;
"""

with open('03_dml_queries.sql', 'w', encoding='utf-8') as f:
    f.write(dml_queries)

print("✓ Created: 03_dml_queries.sql")
