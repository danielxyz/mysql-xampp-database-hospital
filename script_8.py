
# 9. Create project structure document
project_structure = """# Hospital Management System - Project Structure

## 📁 File Organization

```
hospital-management-system/
│
├── SQL Files/
│   ├── 01_database_schema.sql       # Database schema & table creation
│   ├── 02_sample_data.sql           # Sample data untuk testing
│   └── 03_dml_queries.sql           # Contoh query DML lengkap
│
├── Python Application/
│   ├── hospital_db_manager.py       # Main Python application
│   ├── requirements.txt             # Python dependencies
│   └── .env.example                 # Environment configuration template
│
├── Documentation/
│   ├── README.md                    # Project documentation
│   └── PROJECT_STRUCTURE.md         # File ini
│
└── Scripts/
    └── install.ps1                  # PowerShell installation script

```

---

## 📋 File Descriptions

### SQL Files

#### 01_database_schema.sql
**Purpose**: Membuat struktur database dan tabel
**Contains**:
- CREATE DATABASE statement
- 6 CREATE TABLE statements (pasien, dokter, administrator, dokter_admin, pasien_dokter, daftar)
- Foreign key constraints
- CASCADE rules untuk referential integrity

**Usage**:
```sql
source 01_database_schema.sql;
```

#### 02_sample_data.sql
**Purpose**: Mengisi database dengan data sample
**Contains**:
- INSERT statements untuk semua tabel
- Data sample yang realistic dan terstruktur
- Relasi yang valid antar tabel

**Data Sample**:
- 8 pasien
- 5 dokter
- 4 administrator
- 7 relasi dokter-admin
- 8 pemeriksaan pasien
- 8 pendaftaran

**Usage**:
```sql
source 02_sample_data.sql;
```

#### 03_dml_queries.sql
**Purpose**: Koleksi lengkap contoh query DML
**Contains**:
- SELECT (basic & complex)
- SELECT dengan WHERE
- JOIN (INNER, LEFT)
- Fungsi agregat (COUNT, AVG, SUM)
- String functions (UPPER, LOWER, CONCAT, LENGTH)
- BETWEEN operator
- LIKE pattern matching
- ORDER BY
- GROUP BY & HAVING
- UPDATE statements
- DELETE statements
- Subqueries
- UNION
- CASE statements

**Sections**:
- A. SELECT (12 queries)
- B. SELECT BERSYARAT (8 queries)
- C. SELECT JOIN (10 queries)
- D. FUNGSI MATEMATIKA (8 queries)
- E. FUNGSI STRING (7 queries)
- F. BETWEEN (5 queries)
- G. LIKE (7 queries)
- H. ORDER BY (6 queries)
- I. GROUP BY (8 queries)
- J. UPDATE (7 queries)
- K. DELETE (6 queries)
- L. ADVANCED QUERIES (5 queries)

**Total**: 89 contoh query!

---

### Python Application

#### hospital_db_manager.py
**Purpose**: Full-featured Python database management application

**Classes**:
- `HospitalDatabaseManager`: Main class untuk database operations

**Features**:
1. **Connection Management**
   - Connect/disconnect to MySQL
   - Error handling
   - Connection status monitoring

2. **CRUD Operations**
   - CREATE: Insert pasien, dokter, dll
   - READ: Query data dengan berbagai filter
   - UPDATE: Modify existing data
   - DELETE: Remove data dengan safety checks

3. **Complex Queries**
   - Multi-table JOIN
   - Aggregate functions
   - Search dengan LIKE
   - Statistical reports

4. **Utility Functions**
   - Execute SQL files automatically
   - Pretty table printing
   - Input validation
   - Demo operations

5. **Interactive Menu**
   - User-friendly CLI interface
   - Numbered menu options
   - Clear feedback messages

**Usage**:
```bash
python hospital_db_manager.py
```

**Dependencies**: See requirements.txt

---

#### requirements.txt
**Purpose**: Python package dependencies

**Packages**:
1. **mysql-connector-python** (8.2.0)
   - Official MySQL driver untuk Python
   - Direkomendasikan untuk production

2. **prettytable** (3.9.0)
   - Format output tabel yang rapi
   - Optional tapi sangat membantu

3. **python-dotenv** (1.0.0)
   - Load environment variables dari .env file
   - Best practice untuk configuration

**Installation**:
```bash
pip install -r requirements.txt
```

---

#### .env.example
**Purpose**: Template untuk environment configuration

**Variables**:
- DB_HOST: MySQL server host (default: localhost)
- DB_USER: MySQL username (default: root)
- DB_PASSWORD: MySQL password
- DB_NAME: Database name (default: rumahsakit)
- DB_PORT: MySQL port (default: 3306)
- APP_DEBUG: Debug mode flag
- APP_ENV: Environment (development/production)

**Usage**:
1. Copy .env.example to .env
2. Adjust values sesuai setup Anda
3. Python akan load dari .env file

---

### Documentation

#### README.md
**Purpose**: Comprehensive project documentation

**Sections**:
1. Project Description
2. File Structure
3. Installation Guide
4. Usage Instructions
5. Database Schema & ERD
6. Query Examples
7. Python Manager Features
8. Troubleshooting
9. References
10. Development Guide

**Audience**: 
- Students
- Developers
- Database administrators

---

#### PROJECT_STRUCTURE.md (this file)
**Purpose**: Detailed explanation of project organization

**Contents**:
- File tree structure
- Purpose of each file
- Usage instructions
- Best practices

---

### Scripts

#### install.ps1
**Purpose**: PowerShell installation automation

**Steps**:
1. Check Python installation
2. Create virtual environment
3. Activate venv
4. Install dependencies
5. Verify MySQL connection

**Usage** (PowerShell):
```powershell
.\\install.ps1
```

**Requirements**:
- Windows PowerShell
- Python 3.8+
- Internet connection (untuk pip install)

---

## 🔄 Workflow

### Initial Setup
```
1. Run install.ps1 (Windows) atau manual setup
   ↓
2. Start XAMPP (MySQL service)
   ↓
3. Run hospital_db_manager.py
   ↓
4. Select menu 1 (Setup Database)
   ↓
5. Done! Database ready to use
```

### Development Workflow
```
1. Edit SQL files untuk schema changes
   ↓
2. Test queries di phpMyAdmin atau MySQL CLI
   ↓
3. Update Python code jika perlu
   ↓
4. Run & test via Python manager
   ↓
5. Update documentation
```

### Query Testing Workflow
```
1. Write query di 03_dml_queries.sql
   ↓
2. Test di MySQL CLI atau phpMyAdmin
   ↓
3. Verify results
   ↓
4. Implement di Python jika perlu
   ↓
5. Add to documentation
```

---

## 📊 Database Design Principles

### Normalization
- **1NF**: All attributes atomic
- **2NF**: No partial dependencies
- **3NF**: No transitive dependencies

### Relationships
- **One-to-Many**: pasien → pasien_dokter
- **Many-to-Many**: dokter ↔ administrator (via dokter_admin)

### Integrity Constraints
- **Primary Keys**: Unique identifiers
- **Foreign Keys**: Referential integrity
- **CASCADE**: Automatic cleanup on delete/update

---

## 🎯 Learning Objectives

Praktikum ini mengajarkan:

1. **DDL (Data Definition Language)**
   - CREATE DATABASE
   - CREATE TABLE
   - ALTER TABLE
   - Foreign Key constraints

2. **DML (Data Manipulation Language)**
   - INSERT
   - SELECT (basic & complex)
   - UPDATE
   - DELETE

3. **Query Techniques**
   - WHERE clauses
   - JOIN operations
   - Aggregate functions
   - String functions
   - Subqueries
   - Pattern matching

4. **Database Design**
   - ERD creation
   - Normalization
   - Relationship modeling
   - Referential integrity

5. **Application Development**
   - Python-MySQL integration
   - CRUD operations
   - Error handling
   - User interface design

---

## 🔐 Security Considerations

### For Development
- ✅ Default credentials (root/no password) OK
- ✅ localhost only connections
- ✅ No sensitive real data

### For Production (if deployed)
- ❌ Change default credentials
- ❌ Use prepared statements
- ❌ Implement user authentication
- ❌ Hash passwords
- ❌ Use SSL for connections
- ❌ Input validation & sanitization
- ❌ Implement role-based access control

---

## 🚀 Future Enhancements

Possible improvements:
1. **Web Interface**: Flask/Django web application
2. **REST API**: RESTful API endpoints
3. **Authentication**: User login system
4. **Reporting**: PDF/Excel export
5. **Dashboard**: Visual analytics dengan charts
6. **Backup**: Automatic database backup
7. **Logging**: Activity & audit logs
8. **Search**: Advanced search filters
9. **Pagination**: Handle large datasets
10. **Mobile**: Mobile app integration

---

## 📚 Additional Resources

### Recommended Reading
- MySQL Documentation
- Python mysql-connector docs
- Database design patterns
- SQL best practices

### Tools Used
- XAMPP (MySQL + phpMyAdmin)
- Python 3.x
- PowerShell
- Text Editor/IDE

---

**Version**: 1.0  
**Last Updated**: October 2025  
**Status**: Complete & Ready for Use

---

*This structure follows best practices for database project organization and is designed for educational purposes.*
"""

with open('PROJECT_STRUCTURE.md', 'w', encoding='utf-8') as f:
    f.write(project_structure)

print("✓ Created: PROJECT_STRUCTURE.md")
