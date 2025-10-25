
# 7. Create .env.example for configuration
env_example = """# Hospital Management System - Environment Configuration
# Copy this file to .env and adjust the values

# Database Configuration
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=
DB_NAME=rumahsakit
DB_PORT=3306

# Application Configuration
APP_DEBUG=True
APP_ENV=development
"""

with open('.env.example', 'w', encoding='utf-8') as f:
    f.write(env_example)

print("✓ Created: .env.example")
