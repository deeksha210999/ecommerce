# E-Commerce Frontend

Modern React.js frontend for the e-commerce application with clean, minimal UI design.

## 🚀 Features

- **User Authentication**: Signup, login, and logout
- **Product Browsing**: Browse products by category with pagination
- **Product Details**: View detailed product information
- **Shopping Cart**: Add, update, and remove items from cart
- **Order Management**: Place orders and view order history
- **Admin Panel**: Complete admin interface for managing categories, products, and orders
- **Responsive Design**: Fully responsive layout for all devices
- **Clean UI**: Minimal modern design with Indigo accent color

## 📋 Prerequisites

- Node.js 16.x or higher
- npm or yarn package manager
- Backend API running on `http://localhost:8000`

## 🔧 Installation

### 1. Navigate to Frontend Directory

```bash
cd frontend
```

### 2. Install Dependencies

```bash
npm install
```

Or with yarn:

```bash
yarn install
```

## ▶️ Running the Application

### Development Mode

```bash
npm start
```

Or with yarn:

```bash
yarn start
```

The application will start on `http://localhost:3000` and automatically open in your browser.

### Build for Production

```bash
npm run build
```

This creates an optimized production build in the `build` folder.

### Serve Production Build

```bash
npm install -g serve
serve -s build
```

## 🔗 API Configuration

The frontend is configured to connect to the backend API at `http://localhost:8000`.

To change the API URL, edit `src/services/api.js`:

```javascript
const API_BASE_URL = 'http://localhost:8000'; // Change this
```

## 👤 Default Test Accounts

After seeding the backend database, you can use:

### Admin Account
- **Email**: `admin@shopnest.com`
- **Password**: `admin123`
- **Access**: Full admin panel with category, product, and order management

### User Account
- **Email**: `user@shopnest.com`
- **Password**: `user123`
- **Access**: Browse products, manage cart, place orders

## 📱 Application Routes

### Public Routes
- `/` - Home page with product catalog
- `/login` - User login page
- `/signup` - User registration page
- `/product/:id` - Product detail page

### User Routes (Requires Authentication)
- `/cart` - Shopping cart
- `/orders` - Order history

### Admin Routes (Requires Admin Role)
- `/admin` - Admin dashboard
- `/admin/categories` - Category management
- `/admin/products` - Product management
- `/admin/orders` - Order management

## 🎨 UI Theme

The application follows a minimal modern design:

- **Background**: White
- **Borders**: Soft gray
- **Accent Color**: Indigo (#4F46E5)
- **Typography**: DM Sans (body), Fraunces (headings)
- **Layout**: Card-based with clean spacing
- **Responsive**: Mobile-first approach

## 📁 Project Structure

```
frontend/
├── public/
│   └── index.html
├── src/
│   ├── components/          # Reusable components
│   │   ├── Header.js
│   │   ├── ProductCard.js
│   │   ├── Pagination.js
│   │   ├── Modal.js
│   │   └── ProtectedRoute.js
│   ├── pages/               # Page components
│   │   ├── Home.js
│   │   ├── Login.js
│   │   ├── Signup.js
│   │   ├── ProductDetail.js
│   │   ├── Cart.js
│   │   ├── Orders.js
│   │   └── admin/
│   │       ├── AdminLayout.js
│   │       ├── Dashboard.js
│   │       ├── Categories.js
│   │       ├── Products.js
│   │       └── AdminOrders.js
│   ├── context/             # React Context providers
│   │   ├── AuthContext.js
│   │   └── CartContext.js
│   ├── services/             # API service layer
│   │   └── api.js
│   ├── styles/               # Global styles
│   │   └── index.css
│   ├── App.js                # Main app component
│   └── index.js              # Entry point
└── package.json
```

## 🔐 Authentication Flow

1. User signs up or logs in
2. Backend returns JWT token
3. Token stored in `localStorage`
4. Token included in all API requests
5. Protected routes check authentication status
6. Admin routes check for admin role

## 🛒 Shopping Cart Flow

1. User browses products
2. Clicks "Add to Cart" on product
3. Cart item added via API
4. Cart state updated in context
5. Cart icon shows item count
6. User can view/edit cart
7. Checkout creates order
8. Cart cleared after successful order

## 📦 Order Management

### User Flow
1. Add products to cart
2. Go to cart page
3. Enter shipping address
4. Click "Place Order"
5. Order created with status "placed"
6. View order history

### Admin Flow
1. View all orders in admin panel
2. Filter by status
3. Click "Manage" on order
4. Update order status
5. Valid transitions:
   - `placed` → `confirmed` or `cancelled`
   - `confirmed` → `shipped` or `cancelled`
   - `shipped` → `delivered`

## 🎯 Admin Features

### Category Management
- Create categories with name, slug, and description
- Edit existing categories
- Delete categories (soft delete)
- Slug auto-generated from name

### Product Management
- Create products with title, description, price, stock
- Upload product images
- Edit products
- Delete products (soft delete)
- Filter products by category
- View stock levels

### Order Management
- View all orders with customer info
- Filter orders by status
- Update order status
- View order details and items
- Stock restored when order cancelled

## 🐛 Troubleshooting

### Cannot Connect to Backend

**Problem**: API calls fail with network error.

**Solution**:
1. Ensure backend is running on `http://localhost:8000`
2. Check `src/services/api.js` has correct `API_BASE_URL`
3. Verify CORS is enabled in backend
4. Check browser console for errors

### Authentication Not Working

**Problem**: Login succeeds but user not authenticated.

**Solution**:
1. Check browser localStorage for `token` and `user`
2. Verify token is included in API requests
3. Check backend JWT_SECRET_KEY is set
4. Clear localStorage and try again

### Cart Not Updating

**Problem**: Cart doesn't update after adding items.

**Solution**:
1. Check user is logged in
2. Verify API response in browser Network tab
3. Check CartContext is properly wrapping App
4. Refresh page to reload cart

### Images Not Loading

**Problem**: Product images show broken image icon.

**Solution**:
1. Verify backend uploads directory exists
2. Check image URLs in API response
3. Ensure backend static files are served at `/uploads`
4. Check CORS allows image requests

### Admin Panel Not Accessible

**Problem**: Regular users can't access admin routes.

**Solution**:
1. Verify user role is "admin" in backend
2. Check token includes role in payload
3. Logout and login again to refresh token
4. Check ProtectedRoute component logic

## 📝 Environment Variables

Create a `.env` file in the frontend directory (optional):

```env
REACT_APP_API_URL=http://localhost:8000
```

Then update `src/services/api.js`:

```javascript
const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';
```

## 🧪 Testing the Application

### 1. Start Backend

```bash
cd ../backend
source venv/bin/activate
python -m uvicorn app.main:app --reload
```

### 2. Seed Backend Data

```bash
python seed_data.py
```

### 3. Start Frontend

```bash
cd ../frontend
npm start
```

### 4. Test User Flow

1. Open `http://localhost:3000`
2. Sign up as a new user
3. Browse products
4. Add products to cart
5. View cart
6. Place an order
7. View order history

### 5. Test Admin Flow

1. Logout
2. Login as admin (`admin@shopnest.com` / `admin123`)
3. Access admin panel
4. Create categories
5. Create products
6. View and manage orders

## 📚 Available Scripts

- `npm start` - Start development server
- `npm run build` - Build for production
- `npm test` - Run tests
- `npm run eject` - Eject from Create React App (irreversible)

## 🔒 Security Notes

- JWT tokens stored in localStorage
- Tokens expire after 24 hours (configurable)
- Admin routes protected by role check
- API requests include authentication headers
- CORS configured for localhost development

## 🎨 Customization

### Change Theme Colors

Edit `src/styles/index.css`:

```css
:root {
  --color-primary-600: #4F46E5; /* Change this */
  /* ... other colors */
}
```

### Change Fonts

Update `public/index.html`:

```html
<link href="https://fonts.googleapis.com/css2?family=YourFont&display=swap" rel="stylesheet">
```

Then update CSS:

```css
:root {
  --font-sans: 'YourFont', sans-serif;
}
```

## 📚 Additional Resources

- [React Documentation](https://react.dev/)
- [React Router Documentation](https://reactrouter.com/)
- [Create React App Documentation](https://create-react-app.dev/)

## 🎯 Next Steps

1. Ensure backend is running
2. Seed backend data: `python seed_data.py` (in backend directory)
3. Start frontend: `npm start`
4. Open `http://localhost:3000`
5. Login and explore!

## 💡 Tips

- Use browser DevTools to inspect API calls
- Check Network tab for failed requests
- Use React DevTools to debug component state
- Clear localStorage if authentication issues occur
- Check backend logs for API errors

