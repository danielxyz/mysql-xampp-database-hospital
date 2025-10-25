
# Create comprehensive SQL project files based on the praktikum requirements

# 1. Create Database Schema SQL file
database_schema = """-- ================================================
-- DATABASE SCHEMA: Hospital Management System
-- Project: Praktikum 2 - SQL dan DML
-- ================================================

-- Create Database
CREATE DATABASE IF NOT EXISTS rumahsakit;
USE rumahsakit;

-- ================================================
-- TABLE: pasien (Patient)
-- ================================================
CREATE TABLE IF NOT EXISTS pasien (
    id_pasien INT(3) PRIMARY KEY,
    nama_pasien VARCHAR(30) NOT NULL,
    alamat_pasien VARCHAR(100),
    jenis_kelamin VARCHAR(1),
    penyakit VARCHAR(100),
    no_hp VARCHAR(15)
);

-- ================================================
-- TABLE: administrator
-- ================================================
CREATE TABLE IF NOT EXISTS administrator (
    id_admin INT(3) PRIMARY KEY,
    nama_admin VARCHAR(30) NOT NULL,
    waktu_jaga VARCHAR(100)
);

-- ================================================
-- TABLE: dokter (Doctor)
-- ================================================
CREATE TABLE IF NOT EXISTS dokter (
    id_dokter INT(3) PRIMARY KEY,
    nama_dokter VARCHAR(30) NOT NULL,
    alamat_dokter VARCHAR(100),
    tanggal_lahir DATE,
    no_hp VARCHAR(15),
    spesialis VARCHAR(15),
    waktu_kerja VARCHAR(100)
);

-- ================================================
-- TABLE: dokter_admin (Doctor-Admin Relationship)
-- ================================================
CREATE TABLE IF NOT EXISTS dokter_admin (
    id_data INT(3) PRIMARY KEY,
    id_dokter INT(3),
    id_admin INT(3),
    FOREIGN KEY (id_dokter) REFERENCES dokter(id_dokter) 
        ON DELETE CASCADE ON UPDATE CASCADE,
    FOREIGN KEY (id_admin) REFERENCES administrator(id_admin) 
        ON DELETE CASCADE ON UPDATE CASCADE
);

-- ================================================
-- TABLE: pasien_dokter (Patient-Doctor Relationship)
-- ================================================
CREATE TABLE IF NOT EXISTS pasien_dokter (
    id INT(3) PRIMARY KEY,
    id_dokter INT(3),
    id_pasien INT(3),
    waktu_periksa DATE,
    resep VARCHAR(100),
    FOREIGN KEY (id_dokter) REFERENCES dokter(id_dokter) 
        ON DELETE CASCADE ON UPDATE CASCADE,
    FOREIGN KEY (id_pasien) REFERENCES pasien(id_pasien) 
        ON DELETE CASCADE ON UPDATE CASCADE
);

-- ================================================
-- TABLE: daftar (Registration)
-- ================================================
CREATE TABLE IF NOT EXISTS daftar (
    id_daftar INT(3) PRIMARY KEY,
    id_pasien INT(3),
    id_admin INT(3),
    FOREIGN KEY (id_pasien) REFERENCES pasien(id_pasien) 
        ON DELETE CASCADE ON UPDATE CASCADE,
    FOREIGN KEY (id_admin) REFERENCES administrator(id_admin) 
        ON DELETE CASCADE ON UPDATE CASCADE
);
"""

# Save schema file
with open('01_database_schema.sql', 'w', encoding='utf-8') as f:
    f.write(database_schema)

print("✓ Created: 01_database_schema.sql")
