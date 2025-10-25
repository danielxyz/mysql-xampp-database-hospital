
# 2. Create Sample Data Insert SQL file
sample_data = """-- ================================================
-- SAMPLE DATA: Hospital Management System
-- Project: Praktikum 2 - SQL dan DML
-- ================================================

USE rumahsakit;

-- ================================================
-- INSERT DATA: pasien (Patients)
-- ================================================
INSERT INTO pasien (id_pasien, nama_pasien, alamat_pasien, jenis_kelamin, penyakit, no_hp) VALUES
(1, 'Budi Santoso', 'Jl. Merdeka No. 10, Jakarta', 'L', 'Demam Berdarah', '081234567890'),
(2, 'Siti Aminah', 'Jl. Sudirman No. 25, Bandung', 'P', 'Diabetes', '081234567891'),
(3, 'Ahmad Fauzi', 'Jl. Gatot Subroto No. 5, Surabaya', 'L', 'Hipertensi', '081234567892'),
(4, 'Dewi Lestari', 'Jl. Diponegoro No. 15, Yogyakarta', 'P', 'Asma', '081234567893'),
(5, 'Rudi Hartono', 'Jl. Ahmad Yani No. 30, Semarang', 'L', 'Maag Kronis', '081234567894'),
(6, 'Maya Sari', 'Jl. Pahlawan No. 8, Malang', 'P', 'Flu', '081234567895'),
(7, 'Eko Prasetyo', 'Jl. Veteran No. 12, Solo', 'L', 'Migrain', '081234567896'),
(8, 'Rina Wati', 'Jl. Hayam Wuruk No. 20, Denpasar', 'P', 'Anemia', '081234567897');

-- ================================================
-- INSERT DATA: administrator
-- ================================================
INSERT INTO administrator (id_admin, nama_admin, waktu_jaga) VALUES
(1, 'Indah Permata', 'Senin-Jumat 08:00-16:00'),
(2, 'Bambang Wijaya', 'Senin-Jumat 16:00-24:00'),
(3, 'Lina Marlina', 'Sabtu-Minggu 08:00-16:00'),
(4, 'Hadi Gunawan', 'Sabtu-Minggu 16:00-24:00');

-- ================================================
-- INSERT DATA: dokter (Doctors)
-- ================================================
INSERT INTO dokter (id_dokter, nama_dokter, alamat_dokter, tanggal_lahir, no_hp, spesialis, waktu_kerja) VALUES
(1, 'Dr. Agus Salim', 'Jl. Kesehatan No. 1, Jakarta', '1975-05-15', '081298765432', 'Umum', 'Senin-Jumat 09:00-15:00'),
(2, 'Dr. Sri Mulyani', 'Jl. Medika No. 5, Bandung', '1980-08-20', '081298765433', 'Penyakit Dalam', 'Senin-Sabtu 10:00-16:00'),
(3, 'Dr. Hendra Kusuma', 'Jl. Sehat No. 10, Surabaya', '1978-03-10', '081298765434', 'Jantung', 'Selasa-Jumat 08:00-14:00'),
(4, 'Dr. Ratna Sari', 'Jl. Pratama No. 3, Yogyakarta', '1982-11-25', '081298765435', 'Anak', 'Senin-Kamis 09:00-17:00'),
(5, 'Dr. Wawan Setiawan', 'Jl. Griya No. 7, Semarang', '1976-07-30', '081298765436', 'Bedah', 'Rabu-Sabtu 07:00-13:00');

-- ================================================
-- INSERT DATA: dokter_admin (Doctor-Admin Relationships)
-- ================================================
INSERT INTO dokter_admin (id_data, id_dokter, id_admin) VALUES
(1, 1, 1),
(2, 2, 1),
(3, 3, 2),
(4, 4, 3),
(5, 5, 4),
(6, 1, 2),
(7, 2, 3);

-- ================================================
-- INSERT DATA: pasien_dokter (Patient-Doctor Examinations)
-- ================================================
INSERT INTO pasien_dokter (id, id_dokter, id_pasien, waktu_periksa, resep) VALUES
(1, 1, 1, '2025-10-20', 'Paracetamol 3x1, Istirahat'),
(2, 2, 2, '2025-10-21', 'Metformin 2x1, Diet rendah gula'),
(3, 3, 3, '2025-10-22', 'Amlodipine 1x1, Kurangi garam'),
(4, 4, 4, '2025-10-23', 'Salbutamol inhaler, Hindari debu'),
(5, 1, 5, '2025-10-24', 'Antasida 3x1, Makan teratur'),
(6, 1, 6, '2025-10-20', 'Vitamin C, Istirahat cukup'),
(7, 2, 7, '2025-10-21', 'Ibuprofen 3x1, Kompres hangat'),
(8, 4, 8, '2025-10-23', 'Suplemen zat besi, Makan bergizi');

-- ================================================
-- INSERT DATA: daftar (Patient Registrations)
-- ================================================
INSERT INTO daftar (id_daftar, id_pasien, id_admin) VALUES
(1, 1, 1),
(2, 2, 1),
(3, 3, 2),
(4, 4, 3),
(5, 5, 1),
(6, 6, 1),
(7, 7, 2),
(8, 8, 3);
"""

with open('02_sample_data.sql', 'w', encoding='utf-8') as f:
    f.write(sample_data)

print("✓ Created: 02_sample_data.sql")
