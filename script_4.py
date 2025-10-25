
# 5. Create requirements.txt
requirements = """# Hospital Management System - Python Dependencies
# Praktikum 2 - SQL dan DML

# MySQL Connector untuk Python
mysql-connector-python==8.2.0

# Alternative MySQL driver (pilih salah satu)
# PyMySQL==1.1.0

# Pretty Table untuk output yang lebih rapi (optional)
prettytable==3.9.0

# Python dotenv untuk environment variables (optional)
python-dotenv==1.0.0
"""

with open('requirements.txt', 'w', encoding='utf-8') as f:
    f.write(requirements)

print("✓ Created: requirements.txt")
