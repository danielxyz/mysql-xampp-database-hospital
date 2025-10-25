
# 4. Create Python project for database management
python_main = """#!/usr/bin/env python3
\"\"\"
Hospital Management System - Database Manager
Project: Praktikum 2 - SQL dan DML
Author: Database Management Project
Date: October 2025
\"\"\"

import mysql.connector
from mysql.connector import Error
import os
from datetime import datetime

class HospitalDatabaseManager:
    \"\"\"
    Kelas untuk mengelola database sistem rumah sakit
    \"\"\"
    
    def __init__(self, host='localhost', user='root', password='', database='rumahsakit'):
        \"\"\"
        Inisialisasi koneksi database
        \"\"\"
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.connection = None
        
    def connect(self):
        \"\"\"
        Membuat koneksi ke database MySQL
        \"\"\"
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )
            if self.connection.is_connected():
                print(f"✓ Berhasil terhubung ke database '{self.database}'")
                return True
        except Error as e:
            print(f"✗ Error saat koneksi: {e}")
            return False
    
    def disconnect(self):
        \"\"\"
        Menutup koneksi database
        \"\"\"
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("✓ Koneksi database ditutup")
    
    def execute_query(self, query, params=None):
        \"\"\"
        Menjalankan query SQL (INSERT, UPDATE, DELETE)
        \"\"\"
        try:
            cursor = self.connection.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            self.connection.commit()
            print(f"✓ Query berhasil dijalankan ({cursor.rowcount} baris terpengaruh)")
            cursor.close()
            return True
        except Error as e:
            print(f"✗ Error saat menjalankan query: {e}")
            return False
    
    def execute_read_query(self, query, params=None):
        \"\"\"
        Menjalankan query SELECT dan mengembalikan hasil
        \"\"\"
        try:
            cursor = self.connection.cursor(dictionary=True)
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            result = cursor.fetchall()
            cursor.close()
            return result
        except Error as e:
            print(f"✗ Error saat membaca data: {e}")
            return None
    
    def execute_sql_file(self, filename):
        \"\"\"
        Menjalankan file SQL
        \"\"\"
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                sql_script = file.read()
                
            # Split berdasarkan semicolon dan jalankan satu per satu
            statements = sql_script.split(';')
            cursor = self.connection.cursor()
            
            for statement in statements:
                statement = statement.strip()
                if statement and not statement.startswith('--'):
                    try:
                        cursor.execute(statement)
                    except Error as e:
                        # Skip error untuk statement yang sudah ada (CREATE IF NOT EXISTS)
                        if 'already exists' not in str(e):
                            print(f"Warning: {e}")
            
            self.connection.commit()
            cursor.close()
            print(f"✓ File SQL '{filename}' berhasil dijalankan")
            return True
        except FileNotFoundError:
            print(f"✗ File '{filename}' tidak ditemukan")
            return False
        except Error as e:
            print(f"✗ Error: {e}")
            return False
    
    # ===============================================
    # CRUD Operations untuk Pasien
    # ===============================================
    
    def tambah_pasien(self, id_pasien, nama, alamat, jenis_kelamin, penyakit, no_hp):
        \"\"\"
        Menambah data pasien baru
        \"\"\"
        query = \"\"\"
        INSERT INTO pasien (id_pasien, nama_pasien, alamat_pasien, jenis_kelamin, penyakit, no_hp)
        VALUES (%s, %s, %s, %s, %s, %s)
        \"\"\"
        params = (id_pasien, nama, alamat, jenis_kelamin, penyakit, no_hp)
        return self.execute_query(query, params)
    
    def lihat_semua_pasien(self):
        \"\"\"
        Menampilkan semua data pasien
        \"\"\"
        query = "SELECT * FROM pasien"
        return self.execute_read_query(query)
    
    def cari_pasien(self, id_pasien):
        \"\"\"
        Mencari pasien berdasarkan ID
        \"\"\"
        query = "SELECT * FROM pasien WHERE id_pasien = %s"
        return self.execute_read_query(query, (id_pasien,))
    
    def update_pasien(self, id_pasien, nama=None, alamat=None, no_hp=None):
        \"\"\"
        Update data pasien
        \"\"\"
        updates = []
        params = []
        
        if nama:
            updates.append("nama_pasien = %s")
            params.append(nama)
        if alamat:
            updates.append("alamat_pasien = %s")
            params.append(alamat)
        if no_hp:
            updates.append("no_hp = %s")
            params.append(no_hp)
        
        if not updates:
            print("Tidak ada data yang diupdate")
            return False
        
        params.append(id_pasien)
        query = f"UPDATE pasien SET {', '.join(updates)} WHERE id_pasien = %s"
        return self.execute_query(query, tuple(params))
    
    def hapus_pasien(self, id_pasien):
        \"\"\"
        Menghapus data pasien
        \"\"\"
        query = "DELETE FROM pasien WHERE id_pasien = %s"
        return self.execute_query(query, (id_pasien,))
    
    # ===============================================
    # CRUD Operations untuk Dokter
    # ===============================================
    
    def tambah_dokter(self, id_dokter, nama, alamat, tanggal_lahir, no_hp, spesialis, waktu_kerja):
        \"\"\"
        Menambah data dokter baru
        \"\"\"
        query = \"\"\"
        INSERT INTO dokter (id_dokter, nama_dokter, alamat_dokter, tanggal_lahir, no_hp, spesialis, waktu_kerja)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        \"\"\"
        params = (id_dokter, nama, alamat, tanggal_lahir, no_hp, spesialis, waktu_kerja)
        return self.execute_query(query, params)
    
    def lihat_semua_dokter(self):
        \"\"\"
        Menampilkan semua data dokter
        \"\"\"
        query = "SELECT * FROM dokter"
        return self.execute_read_query(query)
    
    # ===============================================
    # Query Kompleks
    # ===============================================
    
    def lihat_pemeriksaan_lengkap(self):
        \"\"\"
        Menampilkan data pemeriksaan dengan informasi lengkap (JOIN)
        \"\"\"
        query = \"\"\"
        SELECT 
            p.nama_pasien,
            p.jenis_kelamin,
            p.penyakit,
            d.nama_dokter,
            d.spesialis,
            pd.waktu_periksa,
            pd.resep
        FROM pasien_dokter pd
        INNER JOIN pasien p ON pd.id_pasien = p.id_pasien
        INNER JOIN dokter d ON pd.id_dokter = d.id_dokter
        ORDER BY pd.waktu_periksa DESC
        \"\"\"
        return self.execute_read_query(query)
    
    def statistik_pasien_per_dokter(self):
        \"\"\"
        Menampilkan statistik jumlah pasien per dokter
        \"\"\"
        query = \"\"\"
        SELECT 
            d.nama_dokter,
            d.spesialis,
            COUNT(pd.id) AS total_pasien
        FROM dokter d
        LEFT JOIN pasien_dokter pd ON d.id_dokter = pd.id_dokter
        GROUP BY d.id_dokter, d.nama_dokter, d.spesialis
        ORDER BY total_pasien DESC
        \"\"\"
        return self.execute_read_query(query)
    
    def cari_pasien_by_nama(self, nama):
        \"\"\"
        Mencari pasien berdasarkan nama (LIKE)
        \"\"\"
        query = "SELECT * FROM pasien WHERE nama_pasien LIKE %s"
        return self.execute_read_query(query, (f"%{nama}%",))


def print_separator():
    \"\"\"Helper function untuk mencetak garis pemisah\"\"\"
    print("=" * 70)


def print_table(data, title="Data"):
    \"\"\"
    Helper function untuk menampilkan data dalam bentuk tabel sederhana
    \"\"\"
    if not data:
        print(f"\\n{title}: Tidak ada data")
        return
    
    print(f"\\n{title}:")
    print_separator()
    
    # Print header
    if isinstance(data, list) and len(data) > 0:
        headers = list(data[0].keys())
        header_format = " | ".join([f"{h:20}" for h in headers])
        print(header_format)
        print_separator()
        
        # Print rows
        for row in data:
            row_format = " | ".join([f"{str(row[h])[:20]:20}" for h in headers])
            print(row_format)
    
    print_separator()
    print(f"Total: {len(data)} baris\\n")


def demo_operations(db):
    \"\"\"
    Fungsi demo untuk menunjukkan berbagai operasi database
    \"\"\"
    print("\\n" + "="*70)
    print("DEMO OPERASI DATABASE - SISTEM RUMAH SAKIT")
    print("="*70 + "\\n")
    
    # 1. Tampilkan semua pasien
    print("\\n[1] MENAMPILKAN SEMUA PASIEN")
    pasien = db.lihat_semua_pasien()
    print_table(pasien, "Data Pasien")
    
    # 2. Tampilkan semua dokter
    print("\\n[2] MENAMPILKAN SEMUA DOKTER")
    dokter = db.lihat_semua_dokter()
    print_table(dokter, "Data Dokter")
    
    # 3. Tampilkan data pemeriksaan lengkap (JOIN)
    print("\\n[3] DATA PEMERIKSAAN LENGKAP (JOIN)")
    pemeriksaan = db.lihat_pemeriksaan_lengkap()
    print_table(pemeriksaan, "Data Pemeriksaan")
    
    # 4. Statistik pasien per dokter (GROUP BY)
    print("\\n[4] STATISTIK PASIEN PER DOKTER (GROUP BY)")
    statistik = db.statistik_pasien_per_dokter()
    print_table(statistik, "Statistik Pasien per Dokter")
    
    # 5. Pencarian pasien (LIKE)
    print("\\n[5] PENCARIAN PASIEN (LIKE)")
    print("Mencari pasien dengan nama mengandung 'Budi'...")
    hasil_cari = db.cari_pasien_by_nama("Budi")
    print_table(hasil_cari, "Hasil Pencarian")


def main():
    \"\"\"
    Fungsi utama program
    \"\"\"
    print("="*70)
    print("HOSPITAL MANAGEMENT SYSTEM - DATABASE MANAGER")
    print("Praktikum 2 - SQL dan DML")
    print("="*70)
    
    # Inisialisasi database manager
    db = HospitalDatabaseManager(
        host='localhost',
        user='root',
        password='',  # Sesuaikan dengan password MySQL Anda
        database='rumahsakit'
    )
    
    # Koneksi ke database
    if not db.connect():
        print("\\nGagal terhubung ke database. Pastikan:")
        print("1. XAMPP/MySQL sudah berjalan")
        print("2. Database 'rumahsakit' sudah dibuat")
        print("3. Username dan password sudah benar")
        return
    
    try:
        # Menu utama
        while True:
            print("\\n" + "="*70)
            print("MENU UTAMA")
            print("="*70)
            print("1. Setup Database (Jalankan SQL files)")
            print("2. Demo Operasi Database")
            print("3. Lihat Semua Pasien")
            print("4. Lihat Semua Dokter")
            print("5. Tambah Pasien Baru")
            print("6. Cari Pasien")
            print("7. Lihat Data Pemeriksaan")
            print("8. Statistik Dokter")
            print("0. Keluar")
            print("="*70)
            
            pilihan = input("\\nPilih menu (0-8): ").strip()
            
            if pilihan == '1':
                print("\\n[SETUP DATABASE]")
                if os.path.exists('01_database_schema.sql'):
                    db.execute_sql_file('01_database_schema.sql')
                if os.path.exists('02_sample_data.sql'):
                    db.execute_sql_file('02_sample_data.sql')
                print("\\n✓ Setup database selesai!")
                
            elif pilihan == '2':
                demo_operations(db)
                
            elif pilihan == '3':
                pasien = db.lihat_semua_pasien()
                print_table(pasien, "Data Pasien")
                
            elif pilihan == '4':
                dokter = db.lihat_semua_dokter()
                print_table(dokter, "Data Dokter")
                
            elif pilihan == '5':
                print("\\n[TAMBAH PASIEN BARU]")
                try:
                    id_p = int(input("ID Pasien: "))
                    nama = input("Nama: ")
                    alamat = input("Alamat: ")
                    jk = input("Jenis Kelamin (L/P): ")
                    penyakit = input("Penyakit: ")
                    hp = input("No HP: ")
                    
                    db.tambah_pasien(id_p, nama, alamat, jk, penyakit, hp)
                except ValueError:
                    print("✗ Input tidak valid")
                    
            elif pilihan == '6':
                print("\\n[CARI PASIEN]")
                nama = input("Masukkan nama pasien: ")
                hasil = db.cari_pasien_by_nama(nama)
                print_table(hasil, "Hasil Pencarian")
                
            elif pilihan == '7':
                pemeriksaan = db.lihat_pemeriksaan_lengkap()
                print_table(pemeriksaan, "Data Pemeriksaan")
                
            elif pilihan == '8':
                statistik = db.statistik_pasien_per_dokter()
                print_table(statistik, "Statistik Pasien per Dokter")
                
            elif pilihan == '0':
                print("\\nTerima kasih! Program selesai.")
                break
                
            else:
                print("\\n✗ Pilihan tidak valid!")
    
    finally:
        # Tutup koneksi database
        db.disconnect()


if __name__ == "__main__":
    main()
"""

with open('hospital_db_manager.py', 'w', encoding='utf-8') as f:
    f.write(python_main)

print("✓ Created: hospital_db_manager.py")
