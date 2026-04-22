# Full-Stack E-Commerce Application

A complete production-ready e-commerce web application with role-based authentication, product catalog, shopping cart, and order management.

## 🏗️ Architecture

- **Backend**: FastAPI (async) with SQLAlchemy
- **Frontend**: React.js with React Router
- **Database**: SQLite (development) or MySQL (production)
- **Authentication**: JWT-based with role-based access control.

## 📁 Project Structure

```
sample/
├── backend/          # FastAPI backend
│   ├── app/         # Application code
│   ├── uploads/     # Product images
│   └── README.md    # Backend setup instructions
├── frontend/         # React frontend
│   ├── src/         # Source code
│   └── README.md    # Frontend setup instructions
└── README.md        # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.9+
- Node.js 16+
- MySQL Server 8.0+ (required)

### Step 1: Setup Backend

```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
pip install "pydantic[email]"

# Setup MySQL database
python setup_mysql.py

# Seed sample data
python seed_data.py  # Create admin user and sample data

# Start server
python -m uvicorn app.main:app --reload
```

Backend runs on `http://localhost:8000`

### Step 2: Setup Frontend

```bash
cd frontend
npm install
npm start
```

Frontend runs on `http://localhost:3000`

### Step 3: Access the Application

- **Frontend**: http://localhost:3000
- **Backend API Docs**: http://localhost:8000/docs
- **Admin Login**: admin@shopnest.com / admin123
- **User Login**: user@shopnest.com / user123

## 📖 Detailed Documentation

- [Backend README](backend/README.md) - Complete backend setup and API documentation
- [Frontend README](frontend/README.md) - Frontend setup and usage guide

## ✨ Features

### User Features
- User registration and authentication
- Browse products by category
- Product search and pagination
- Shopping cart management
- Order placement and tracking
- Order history

### Admin Features
- Category management (CRUD)
- Product management (CRUD) with image upload
- Order management and status updates
- View all orders with customer information
- Dashboard with statistics

## 🔐 Default Accounts

After running `seed_data.py`:

**Admin:**
- Email: `admin@shopnest.com`
- Password: `admin123`

**User:**
- Email: `user@shopnest.com`
- Password: `user123`

## 🛠️ Technology Stack

### Backend
- FastAPI - Modern async web framework
- SQLAlchemy (async) - ORM
- SQLite/MySQL - Database
- JWT - Authentication
- Pydantic - Data validation
- Alembic - Database migrations

### Frontend
- React.js - UI library
- React Router - Routing
- Plain CSS - Styling (no UI libraries)
- Context API - State management

## 📝 Development Notes

- Backend uses SQLite by default (no MySQL setup required)
- All images stored locally in `backend/uploads/`
- JWT tokens expire after 24 hours
- Cart persists in database per user
- Orders use atomic transactions for stock management

## 🐛 Troubleshooting

### Backend won't start
- Ensure you're in the `backend` directory
- Check virtual environment is activated
- Verify all dependencies installed
- Check port 8000 is available

### Frontend won't connect
- Ensure backend is running on port 8000
- Check CORS settings in backend
- Verify API_BASE_URL in `src/services/api.js`

### Database errors
- Ensure MySQL server is running
- Run `python setup_mysql.py` to create database
- Verify credentials in `.env` match your MySQL setup
- Run `python seed_data.py` to initialize data

## 📚 API Documentation

Once backend is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🎯 Testing Checklist

- [ ] Backend starts successfully
- [ ] Frontend starts successfully
- [ ] Can register new user
- [ ] Can login as user
- [ ] Can login as admin
- [ ] Can browse products
- [ ] Can add products to cart
- [ ] Can place order
- [ ] Admin can create categories
- [ ] Admin can create products
- [ ] Admin can manage orders

## 📄 License

This is a sample project for educational purposes.

## 🤝 Support

For issues or questions:
1. Check the respective README files
2. Review API documentation at `/docs`
3. Check browser console and backend logs

---

**Happy Coding! 🚀**

