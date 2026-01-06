#!/bin/bash

# MySQL Database Setup Script
# This script creates the database and user for the e-commerce application

echo "🚀 Setting up MySQL database for E-Commerce application..."

# Database configuration
DB_NAME="ecommerce_db"
DB_USER="root"
DB_PASSWORD="password"
DB_HOST="localhost"
DB_PORT="3306"

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Check if MySQL is running
echo -e "${YELLOW}Checking MySQL connection...${NC}"
if ! mysql -u "$DB_USER" -p"$DB_PASSWORD" -e "SELECT 1" &>/dev/null; then
    echo -e "${RED}❌ Cannot connect to MySQL.${NC}"
    echo "Please ensure MySQL is running and credentials are correct."
    echo ""
    echo "You can test connection with:"
    echo "  mysql -u $DB_USER -p$DB_PASSWORD"
    echo ""
    echo "Or update the credentials in this script and .env file."
    exit 1
fi

echo -e "${GREEN}✅ MySQL connection successful${NC}"

# Create database
echo -e "${YELLOW}Creating database '$DB_NAME'...${NC}"
mysql -u "$DB_USER" -p"$DB_PASSWORD" <<EOF
CREATE DATABASE IF NOT EXISTS $DB_NAME CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
EOF

if [ $? -eq 0 ]; then
    echo -e "${GREEN}✅ Database '$DB_NAME' created successfully${NC}"
else
    echo -e "${RED}❌ Failed to create database${NC}"
    exit 1
fi

# Verify database exists
echo -e "${YELLOW}Verifying database...${NC}"
DB_EXISTS=$(mysql -u "$DB_USER" -p"$DB_PASSWORD" -e "SHOW DATABASES LIKE '$DB_NAME';" | grep "$DB_NAME")

if [ -n "$DB_EXISTS" ]; then
    echo -e "${GREEN}✅ Database '$DB_NAME' exists and is ready${NC}"
else
    echo -e "${RED}❌ Database verification failed${NC}"
    exit 1
fi

echo ""
echo -e "${GREEN}🎉 MySQL setup complete!${NC}"
echo ""
echo "Next steps:"
echo "1. Update .env file with your MySQL credentials if different"
echo "2. Run: python seed_data.py"
echo "3. Start the server: python -m uvicorn app.main:app --reload"
echo ""
echo "Database connection string:"
echo "  mysql+aiomysql://$DB_USER:$DB_PASSWORD@$DB_HOST:$DB_PORT/$DB_NAME"

