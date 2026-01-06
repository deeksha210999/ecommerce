"""
MySQL Database Setup Script
Creates the database for the e-commerce application.
"""

import sys
import pymysql
from pymysql import Error

# Database configuration - Update these if needed
DB_CONFIG = {
    'host': 'localhost',
    'port': 3306,
    'user': 'root',
    'password': 'admin123',
    'database': '2db',
    'charset': 'utf8mb4'
}




def create_database():
    """Create the database if it doesn't exist."""
    try:
        # Connect without specifying database
        connection = pymysql.connect(
            host=DB_CONFIG['host'],
            port=DB_CONFIG['port'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password'],
            charset=DB_CONFIG['charset']
        )
        
        with connection.cursor() as cursor:
            # Create database
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_CONFIG['database']} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
            print(f"✅ Database '{DB_CONFIG['database']}' created successfully")
        
        connection.close()
        return True
        
    except Error as e:
        print(f"❌ Error creating database: {e}")
        return False


def verify_connection():
    """Verify connection to MySQL server."""
    try:
        connection = pymysql.connect(
            host=DB_CONFIG['host'],
            port=DB_CONFIG['port'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password']
        )
        connection.close()
        print("✅ MySQL connection successful")
        return True
    except Error as e:
        print(f"❌ Cannot connect to MySQL: {e}")
        print("\nPlease ensure:")
        print("1. MySQL server is running")
        print("2. Credentials are correct (update DB_CONFIG in this script)")
        print("3. User has CREATE DATABASE privileges")
        return False


if __name__ == "__main__":
    print("🚀 Setting up MySQL database for E-Commerce application...\n")
    
    # Verify connection
    if not verify_connection():
        sys.exit(1)
    
    # Create database
    if create_database():
        print("\n🎉 MySQL setup complete!")
        print("\nNext steps:")
        print("1. Update .env file with your MySQL credentials if different")
        print("2. Run: python seed_data.py")
        print("3. Start the server: python -m uvicorn app.main:app --reload")
        print(f"\nDatabase connection string:")
        print(f"  mysql+aiomysql://{DB_CONFIG['user']}:{DB_CONFIG['password']}@{DB_CONFIG['host']}:{DB_CONFIG['port']}/{DB_CONFIG['database']}")
    else:
        sys.exit(1)

