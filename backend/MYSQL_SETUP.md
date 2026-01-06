# MySQL Setup Guide

Complete guide for setting up MySQL database for the E-Commerce application.

## 📋 Prerequisites

- MySQL Server 8.0 or higher installed
- MySQL client tools installed
- Root access or user with CREATE DATABASE privileges

## 🔧 Installation

### macOS

```bash
# Install MySQL using Homebrew
brew install mysql

# Start MySQL service
brew services start mysql

# Verify installation
mysql --version
```

### Ubuntu/Debian

```bash
# Update package list
sudo apt update

# Install MySQL server
sudo apt install mysql-server

# Start MySQL service
sudo systemctl start mysql
sudo systemctl enable mysql

# Secure installation (optional)
sudo mysql_secure_installation
```

### Windows

1. Download MySQL Installer from [MySQL Official Website](https://dev.mysql.com/downloads/mysql/)
2. Run the installer
3. Choose "Developer Default" or "Server only"
4. Follow installation wizard
5. Set root password during installation

## 🗄️ Database Setup

### Option 1: Automated Setup (Recommended)

**Using Python Script:**
```bash
cd backend
source venv/bin/activate
python setup_mysql.py
```

**Using Shell Script:**
```bash
cd backend
chmod +x setup_mysql.sh
./setup_mysql.sh
```

### Option 2: Manual Setup

1. **Connect to MySQL:**
   ```bash
   mysql -u root -p
   ```

2. **Create Database:**
   ```sql
   CREATE DATABASE IF NOT EXISTS ecommerce_db 
   CHARACTER SET utf8mb4 
   COLLATE utf8mb4_unicode_ci;
   ```

3. **Verify Database:**
   ```sql
   SHOW DATABASES LIKE 'ecommerce_db';
   ```

4. **Exit MySQL:**
   ```sql
   EXIT;
   ```

## ⚙️ Configuration

### Update .env File

Edit `backend/.env` with your MySQL credentials:

```env
DATABASE_URL=mysql+aiomysql://username:password@host:port/database
```

**Default Configuration:**
```env
DATABASE_URL=mysql+aiomysql://root:password@localhost:3306/ecommerce_db
```

### Connection String Format

```
mysql+aiomysql://[username]:[password]@[host]:[port]/[database]
```

**Components:**
- `username`: MySQL user (default: `root`)
- `password`: MySQL password
- `host`: MySQL server host (default: `localhost`)
- `port`: MySQL port (default: `3306`)
- `database`: Database name (default: `ecommerce_db`)

## 🔐 User Permissions

### Create Dedicated User (Recommended for Production)

```sql
-- Create user
CREATE USER 'ecommerce_user'@'localhost' IDENTIFIED BY 'secure_password';

-- Grant privileges
GRANT ALL PRIVILEGES ON ecommerce_db.* TO 'ecommerce_user'@'localhost';

-- Apply changes
FLUSH PRIVILEGES;
```

Then update `.env`:
```env
DATABASE_URL=mysql+aiomysql://ecommerce_user:secure_password@localhost:3306/ecommerce_db
```

## ✅ Verification

### Test Connection

```bash
# Test MySQL connection
mysql -u root -p -e "SELECT 1;"

# Test database exists
mysql -u root -p -e "USE ecommerce_db; SHOW TABLES;"
```

### Test from Python

```python
import pymysql

try:
    connection = pymysql.connect(
        host='localhost',
        user='root',
        password='password',
        database='ecommerce_db'
    )
    print("✅ Connection successful!")
    connection.close()
except Exception as e:
    print(f"❌ Connection failed: {e}")
```

## 🚀 Next Steps

1. **Initialize Database Tables:**
   ```bash
   python seed_data.py
   ```
   This will create all tables and seed initial data.

2. **Start Backend Server:**
   ```bash
   python -m uvicorn app.main:app --reload
   ```

3. **Verify API:**
   Visit `http://localhost:8000/health` to verify backend is running.

## 🐛 Common Issues

### Issue: "Access denied for user"

**Solution:**
- Verify username and password in `.env`
- Check user has proper permissions:
  ```sql
  GRANT ALL PRIVILEGES ON ecommerce_db.* TO 'root'@'localhost';
  FLUSH PRIVILEGES;
  ```

### Issue: "Can't connect to MySQL server"

**Solution:**
- Ensure MySQL service is running:
  ```bash
  # macOS
  brew services list
  
  # Linux
  sudo systemctl status mysql
  
  # Windows
  net start MySQL
  ```

### Issue: "Unknown database 'ecommerce_db'"

**Solution:**
- Run setup script: `python setup_mysql.py`
- Or create manually:
  ```sql
  CREATE DATABASE ecommerce_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
  ```

### Issue: "Character set issues"

**Solution:**
- Ensure database uses utf8mb4:
  ```sql
  ALTER DATABASE ecommerce_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
  ```

## 📚 Additional Resources

- [MySQL Official Documentation](https://dev.mysql.com/doc/)
- [PyMySQL Documentation](https://pymysql.readthedocs.io/)
- [SQLAlchemy MySQL Documentation](https://docs.sqlalchemy.org/en/20/dialects/mysql.html)

## 🔄 Switching Back to SQLite

If you need to switch back to SQLite for development:

1. Update `.env`:
   ```env
   DATABASE_URL=sqlite+aiosqlite:///./ecommerce.db
   ```

2. Install SQLite driver:
   ```bash
   pip install aiosqlite
   ```

3. Restart the server.

