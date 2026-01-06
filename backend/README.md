# E-Commerce Backend API

Full-stack e-commerce backend built with FastAPI, SQLAlchemy (async), and SQLite/MySQL.

## 🚀 Features

- **Authentication & Authorization**: JWT-based auth with role-based access control (Admin & User)
- **Product Management**: CRUD operations for products with image upload
- **Category Management**: Organize products by categories
- **Shopping Cart**: Persistent cart system for authenticated users
- **Order Management**: Complete order lifecycle with status tracking
- **Database**: Async SQLAlchemy with SQLite (dev) or MySQL (production)
- **API Documentation**: Auto-generated OpenAPI docs at `/docs`

## 📋 Prerequisites

- Python 3.9 or higher
- pip (Python package manager)
- MySQL Server 8.0 or higher (required)

## 🔧 Installation

### 1. Navigate to Backend Directory

```bash
cd backend
```

### 2. Create Virtual Environment

```bash
python3 -m venv venv
```

### 3. Activate Virtual Environment

**On macOS/Linux:**
```bash
source venv/bin/activate
```

**On Windows:**
```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
pip install "pydantic[email]"
```

### 5. Setup MySQL Database

**Option A: Using Python Script (Recommended)**

```bash
python setup_mysql.py
```

**Option B: Using Shell Script**

```bash
chmod +x setup_mysql.sh
./setup_mysql.sh
```

**Option C: Manual Setup**

```bash
mysql -u root -p
```

Then run:
```sql
CREATE DATABASE IF NOT EXISTS ecommerce_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
EXIT;
```

### 6. Configure Environment Variables

The `.env` file is already configured for MySQL. Update credentials if needed:

```env
# Database Configuration - MySQL
DATABASE_URL=mysql+aiomysql://root:password@localhost:3306/ecommerce_db

# JWT Configuration
JWT_SECRET_KEY=your-super-secret-key-change-in-production-minimum-32-chars
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440

# Server Configuration
HOST=0.0.0.0
PORT=8000
DEBUG=True

# Upload Configuration
UPLOAD_DIR=uploads
MAX_FILE_SIZE=5242880
```

**Update MySQL credentials** in `.env` if your MySQL setup differs:
- `root` → your MySQL username
- `password` → your MySQL password
- `localhost:3306` → your MySQL host and port
- `ecommerce_db` → your database name

### 7. Initialize Database and Seed Data

The database tables will be automatically created on first run. To seed sample data:

```bash
python seed_data.py
```

This creates:
- Admin user: `admin@shopnest.com` / `admin123`
- Test user: `user@shopnest.com` / `user123`
- Sample categories and products

## ▶️ Running the Server

### Development Mode (with auto-reload)

**IMPORTANT**: Run from the `backend` directory, not from `backend/app`:

```bash
# Make sure you're in the backend directory
cd backend

# Activate virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate     # On Windows

# Run the server
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

Or use the shorter command:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### Production Mode

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## 📡 API Endpoints

Once running, access:

- **API Base URL**: `http://localhost:8000`
- **Interactive API Docs**: `http://localhost:8000/docs`
- **Alternative Docs**: `http://localhost:8000/redoc`
- **Health Check**: `http://localhost:8000/health`

### Available Endpoints

#### Authentication
- `POST /auth/signup` - Register new user
- `POST /auth/login` - Login user

#### Categories (Public)
- `GET /categories` - Get all active categories

#### Categories (Admin Only)
- `POST /categories` - Create category
- `PUT /categories/{id}` - Update category
- `DELETE /categories/{id}` - Delete category

#### Products (Public)
- `GET /products/{id}` - Get product by ID
- `GET /categories/{id}/products` - Get products by category (paginated)

#### Products (Admin Only)
- `POST /products` - Create product (with image upload)
- `PUT /products/{id}` - Update product
- `DELETE /products/{id}` - Delete product

#### Cart (Authenticated Users)
- `GET /cart` - Get user's cart
- `POST /cart/add` - Add item to cart
- `PUT /cart/update` - Update cart item quantity
- `DELETE /cart/remove/{item_id}` - Remove item from cart

#### Orders (Authenticated Users)
- `POST /orders/checkout` - Create order from cart
- `GET /orders/my-orders` - Get user's order history

#### Orders (Admin Only)
- `GET /orders/all` - Get all orders
- `PUT /orders/{id}/status` - Update order status

## 🔐 Authentication

All protected endpoints require a JWT token in the Authorization header:

```
Authorization: Bearer <your-token>
```

Tokens are returned on successful login/signup.

## 🧪 Testing the API

### 1. Create Admin User

```bash
python seed_data.py
```

### 2. Login as Admin

```bash
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@shopnest.com","password":"admin123"}'
```

Save the `access_token` from the response.

### 3. Create a Category

```bash
curl -X POST http://localhost:8000/categories \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <your-token>" \
  -d '{
    "name": "Electronics",
    "slug": "electronics",
    "description": "Electronic devices"
  }'
```

### 4. Create a Product

```bash
curl -X POST http://localhost:8000/products \
  -H "Authorization: Bearer <your-token>" \
  -F "title=Wireless Headphones" \
  -F "description=Premium noise-cancelling headphones" \
  -F "price=199.99" \
  -F "stock=50" \
  -F "category_id=1" \
  -F "image=@/path/to/image.jpg"
```

## 📁 Project Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app entry point
│   ├── config.py            # Configuration settings
│   ├── database.py          # Database connection
│   ├── dependencies.py      # Auth dependencies
│   ├── models/              # SQLAlchemy models
│   │   ├── user.py
│   │   ├── category.py
│   │   ├── product.py
│   │   ├── cart.py
│   │   └── order.py
│   ├── schemas/             # Pydantic schemas
│   │   ├── user.py
│   │   ├── category.py
│   │   ├── product.py
│   │   ├── cart.py
│   │   └── order.py
│   ├── routers/             # API route handlers
│   │   ├── auth.py
│   │   ├── categories.py
│   │   ├── products.py
│   │   ├── cart.py
│   │   └── orders.py
│   ├── services/            # Business logic
│   │   ├── auth.py
│   │   ├── category.py
│   │   ├── product.py
│   │   ├── cart.py
│   │   └── order.py
│   └── utils/               # Utilities
│       ├── security.py      # JWT & password hashing
│       └── exceptions.py    # Custom exceptions
├── uploads/                 # Product images storage
├── alembic/                 # Database migrations
├── alembic.ini
├── requirements.txt
├── seed_data.py             # Seed script
├── create_admin.py          # Admin creation script
└── .env                     # Environment variables
```

## 🗄️ MySQL Setup Instructions

### Installing MySQL

**macOS (Homebrew):**
```bash
brew install mysql
brew services start mysql
```

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install mysql-server
sudo systemctl start mysql
sudo systemctl enable mysql
```

**Windows:**
Download and install from [MySQL Official Website](https://dev.mysql.com/downloads/mysql/)

### Creating Database

**Method 1: Using Setup Script (Recommended)**
```bash
python setup_mysql.py
```

**Method 2: Manual Creation**
```bash
mysql -u root -p
```

Then execute:
```sql
CREATE DATABASE ecommerce_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
EXIT;
```

### Updating Credentials

If your MySQL credentials differ from defaults, update `.env`:

```env
DATABASE_URL=mysql+aiomysql://YOUR_USER:YOUR_PASSWORD@YOUR_HOST:YOUR_PORT/ecommerce_db
```

### Testing Connection

```bash
mysql -u root -p -e "SHOW DATABASES LIKE 'ecommerce_db';"
```

## 🐛 Troubleshooting

### ModuleNotFoundError: No module named 'app'

**Problem**: Running uvicorn from wrong directory.

**Solution**: Always run from the `backend` directory:
```bash
cd backend
uvicorn app.main:app --reload
```

### Database Connection Error

**Problem**: MySQL connection fails.

**Solution**: 
1. Ensure MySQL server is running:
   ```bash
   # macOS (Homebrew)
   brew services start mysql
   
   # Linux
   sudo systemctl start mysql
   
   # Windows
   net start MySQL
   ```

2. Verify MySQL credentials:
   ```bash
   mysql -u root -p
   ```

3. Check `.env` file has correct credentials:
   ```
   DATABASE_URL=mysql+aiomysql://username:password@host:port/database
   ```

4. Ensure database exists:
   ```bash
   python setup_mysql.py
   ```

5. Verify user has proper permissions:
   ```sql
   GRANT ALL PRIVILEGES ON ecommerce_db.* TO 'root'@'localhost';
   FLUSH PRIVILEGES;
   ```

**Note**: For development/testing, you can switch to SQLite by updating `.env`:
   ```
   DATABASE_URL=sqlite+aiosqlite:///./ecommerce.db
   ```
   Then install: `pip install aiosqlite`

### Port Already in Use

**Problem**: Port 8000 is already in use.

**Solution**: 
```bash
# Kill process on port 8000
lsof -ti:8000 | xargs kill -9

# Or use a different port
uvicorn app.main:app --port 8001
```

### Email Validation Error

**Problem**: `email-validator is not installed`

**Solution**:
```bash
pip install "pydantic[email]"
```

## 📝 Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_URL` | Database connection string | `mysql+aiomysql://root:password@localhost:3306/ecommerce_db` |
| `JWT_SECRET_KEY` | Secret key for JWT tokens | Required |
| `JWT_ALGORITHM` | JWT algorithm | `HS256` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token expiration time | `1440` (24 hours) |
| `HOST` | Server host | `0.0.0.0` |
| `PORT` | Server port | `8000` |
| `DEBUG` | Debug mode | `True` |
| `UPLOAD_DIR` | Upload directory | `uploads` |
| `MAX_FILE_SIZE` | Max file size in bytes | `5242880` (5MB) |

## 🔒 Security Notes

- Change `JWT_SECRET_KEY` in production
- Use strong passwords
- Enable HTTPS in production
- Validate file uploads
- Use environment variables for secrets

## 📚 Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy Async Documentation](https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html)
- [Pydantic Documentation](https://docs.pydantic.dev/)

## 🎯 Next Steps

1. Start the backend server
2. Seed sample data: `python seed_data.py`
3. Test API endpoints at `http://localhost:8000/docs`
4. Start the frontend (see frontend README)

