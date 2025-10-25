
# 10. Create a quick start guide
quickstart = """# 🚀 Quick Start Guide
**Hospital Management System - Praktikum 2 SQL DML**

## ⚡ 5-Minute Setup

### Step 1: Prerequisites
✅ XAMPP installed (with MySQL)  
✅ Python 3.8+ installed  
✅ All project files downloaded

---

### Step 2: Start XAMPP
1. Open **XAMPP Control Panel**
2. Click **Start** pada MySQL
3. Click **Start** pada Apache (optional, untuk phpMyAdmin)

---

### Step 3: Install Python Dependencies

**Windows PowerShell:**
```powershell
# Option A: Use installer script (RECOMMENDED)
.\\install.ps1

# Option B: Manual installation
python -m venv venv
.\\venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

### Step 4: Setup Database

**Option A: Using Python Manager (EASIEST)**
```bash
python hospital_db_manager.py
# Pilih menu: 1 (Setup Database)
```

**Option B: Using phpMyAdmin**
1. Open browser: `http://localhost/phpmyadmin`
2. Click **SQL** tab
3. Copy-paste isi `01_database_schema.sql`
4. Click **Go**
5. Repeat untuk `02_sample_data.sql`

**Option C: Using MySQL CLI**
```bash
mysql -u root -p
source 01_database_schema.sql;
source 02_sample_data.sql;
```

---

### Step 5: Run the Application
```bash
python hospital_db_manager.py
```

**Try these menus:**
- Menu 2: Demo operations
- Menu 3: View all patients
- Menu 7: View examinations with JOIN

---

## 🎯 What's Included?

| File | Description |
|------|-------------|
| `01_database_schema.sql` | Database structure (6 tables) |
| `02_sample_data.sql` | Sample data (8 patients, 5 doctors) |
| `03_dml_queries.sql` | 89 example queries! |
| `hospital_db_manager.py` | Full Python application |
| `README.md` | Complete documentation |

---

## 🔍 Quick Commands

### View Data
```python
# In Python manager:
Menu 3 → View all patients
Menu 4 → View all doctors
Menu 7 → View examinations (JOIN query)
Menu 8 → Statistics by doctor (GROUP BY)
```

### Run Custom Query
```bash
# In MySQL CLI:
mysql -u root -p rumahsakit
SELECT * FROM pasien WHERE jenis_kelamin = 'P';
```

### In phpMyAdmin
```sql
-- Paste this in SQL tab:
SELECT 
    p.nama_pasien,
    d.nama_dokter,
    pd.waktu_periksa,
    pd.resep
FROM pasien_dokter pd
JOIN pasien p ON pd.id_pasien = p.id_pasien
JOIN dokter d ON pd.id_dokter = d.id_dokter;
```

---

## ❓ Common Issues

### "Can't connect to MySQL"
**Fix**: Start MySQL di XAMPP Control Panel

### "Database doesn't exist"
**Fix**: Run setup (Menu 1 in Python manager)

### "Module not found"
**Fix**: 
```bash
pip install mysql-connector-python
```

### "Permission denied" (PowerShell)
**Fix**:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

## 📖 Learn More

- Full documentation: `README.md`
- Project structure: `PROJECT_STRUCTURE.md`
- All queries: `03_dml_queries.sql`

---

## 🎓 Learning Path

1. ✅ Setup database (you're here!)
2. 📖 Read README.md untuk theory
3. 🔍 Explore `03_dml_queries.sql` contoh queries
4. 💻 Run queries di phpMyAdmin
5. 🐍 Study Python code di `hospital_db_manager.py`
6. 🚀 Modify & experiment!

---

## 📝 Practice Exercises

Try these challenges:

**Beginner:**
1. Add new patient via Python manager
2. Search patient by name
3. View doctor statistics

**Intermediate:**
4. Write query untuk mencari pasien di Jakarta
5. Count total pemeriksaan per bulan
6. Find doctors dengan > 2 patients

**Advanced:**
7. Create stored procedure
8. Add transaction handling
9. Implement soft delete
10. Create backup script

---

## ✨ Next Steps

- ✅ Database setup complete
- ✅ Sample data loaded
- ✅ Application running

**Now you can:**
- 📊 Run complex queries
- 🔄 Practice CRUD operations
- 📈 Analyze patient data
- 🎯 Complete praktikum assignments

---

**Ready to explore? Start with Menu 2 (Demo Operations)!**

*Happy Learning! 🎉*
"""

with open('QUICKSTART.md', 'w', encoding='utf-8') as f:
    f.write(quickstart)

print("✓ Created: QUICKSTART.md")
print("\n" + "="*70)
print("PROJECT FILES SUMMARY")
print("="*70)
