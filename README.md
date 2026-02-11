# Bakery ERP System

A complete bakery management system with ERP modules, customer portal, login/signup system, and integrated chatbot. Built with Flask and optimized for Termux (Android).

## Features

### ERP Modules
- **Sales Management**: Create invoices, record payments, track customer balances
- **Purchases Management**: Purchase orders, supplier management, payment tracking
- **Production Management**: Production orders, recipes/BOM, waste recording
- **Inventory Management**: Stock tracking, movements, low stock alerts

### Customer Portal
- **Product Catalog**: Browse products with categories and search
- **Shopping Cart**: Add to cart, update quantities, checkout
- **Order History**: View past orders and their status
- **Chat Bot**: Customer support with predefined responses

### User Management
- **Login/Signup**: Secure authentication with password hashing
- **Role-based Access**: Admin, Manager, Cashier, Customer roles
- **User Profiles**: Manage account details and passwords

## Tech Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML + CSS + Vanilla JavaScript
- **Database**: SQLite
- **Environment**: Optimized for Termux (Android)

## Project Structure

```
bakery_erp/
├── app.py                 # Main Flask application
├── config.py              # Configuration settings
├── database.py            # Database initialization and helpers
├── database.db            # SQLite database (created on first run)
├── README.md              # This file
├── requirements.txt       # Python dependencies
├── blueprints/            # Flask blueprints
│   ├── __init__.py
│   ├── auth.py            # Authentication (login/signup)
│   ├── dashboard.py       # Dashboard and reports
│   ├── sales.py           # Sales management
│   ├── purchases.py       # Purchase orders
│   ├── production.py      # Production management
│   ├── inventory.py       # Inventory management
│   └── customer.py        # Customer portal
├── static/                # Static assets
│   ├── css/
│   │   └── style.css      # Main stylesheet
│   ├── js/
│   │   ├── main.js        # Main JavaScript
│   │   └── chatbot.js     # Chatbot logic
│   └── images/            # Product images
└── templates/             # HTML templates
    ├── base.html          # Base template
    ├── index.html         # Home page
    ├── auth/              # Auth templates
    │   ├── login.html
    │   └── signup.html
    ├── dashboard/         # Dashboard templates
    │   ├── index.html
    │   ├── sales.html
    │   ├── new_sale.html
    │   ├── purchases.html
    │   ├── production.html
    │   └── inventory.html
    └── customer/          # Customer templates
        ├── browse.html
        └── chat.html
```

## Installation

### Prerequisites
- Python 3.7+
- pip

### Termux Setup

1. **Update packages:**
```bash
pkg update && pkg upgrade
```

2. **Install Python:**
```bash
pkg install python
```

3. **Install Git (optional):**
```bash
pkg install git
```

4. **Clone or download the project:**
```bash
cd ~
# If using git:
git clone <repository-url>
cd bakery_erp

# Or manually copy files to ~/bakery_erp
```

5. **Install dependencies:**
```bash
pip install flask werkzeug
```

6. **Run the application:**
```bash
python app.py
```

7. **Access the application:**
Open your browser and go to:
- Local: `http://localhost:5000`
- Network: `http://<your-ip>:5000`

## Default Login Credentials

| Role     | Username   | Password     |
|----------|------------|--------------|
| Admin    | admin      | admin123     |
| Manager  | manager    | manager123   |
| Cashier  | cashier    | cashier123   |
| Customer | customer1  | customer123  |

## Usage

### Staff Portal
1. Login with staff credentials
2. Access dashboard for overview
3. Manage sales, purchases, production, and inventory
4. View reports and analytics

### Customer Portal
1. Sign up for a new account or login
2. Browse products by category
3. Add items to cart
4. Place orders
5. Chat with the bakery bot for support

### Chatbot Commands
The chatbot understands various queries:
- "hours" - Opening hours
- "products" - Product categories
- "bread", "cake", "croissant" - Specific products
- "price" - Pricing information
- "delivery" - Delivery options
- "contact" - Contact information
- "custom" - Custom orders

## Database Schema

### Tables
- **users**: User accounts and authentication
- **customers**: Customer information
- **suppliers**: Supplier information
- **inventory_items**: Raw materials and supplies
- **products**: Finished goods for sale
- **recipes**: Bill of materials (BOM)
- **production_orders**: Production planning
- **sales**: Sales invoices
- **sales_items**: Invoice line items
- **purchase_orders**: Purchase orders
- **purchase_items**: PO line items
- **stock_movements**: Inventory transactions
- **cart**: Customer shopping cart

## Configuration

Edit `config.py` to customize:
- Secret key
- Database path
- Product categories
- Units of measurement
- Chatbot responses

## API Endpoints

### Sales
- `GET /sales/` - View all sales
- `GET /sales/new` - Create new sale form
- `POST /sales/new` - Create new sale
- `GET /sales/<id>` - View sale details
- `POST /sales/<id>/payment` - Record payment

### Purchases
- `GET /purchases/` - View all POs
- `GET /purchases/new` - Create new PO form
- `POST /purchases/new` - Create new PO
- `GET /purchases/<id>` - View PO details
- `POST /purchases/<id>/receive` - Receive order

### Production
- `GET /production/` - View production orders
- `GET /production/new` - Create new order form
- `POST /production/new` - Create new order
- `POST /production/<id>/complete` - Complete order

### Inventory
- `GET /inventory/` - View inventory
- `POST /inventory/add` - Add new item
- `GET /inventory/<id>` - View item details
- `POST /inventory/movement` - Record movement

### Customer
- `GET /customer/browse` - Browse products
- `GET /customer/cart` - View cart
- `POST /customer/cart/add` - Add to cart
- `POST /customer/checkout` - Place order
- `GET /customer/chat` - Chat interface
- `POST /customer/api/chat` - Chat API

## Development

### Adding New Features
1. Create blueprint in `blueprints/`
2. Add templates in `templates/`
3. Register blueprint in `app.py`

### Customizing Chatbot
Edit `static/js/chatbot.js` to add new responses:
```javascript
const CHATBOT_RESPONSES = {
    'your-keyword': 'Your response here',
    // ...
};
```

### Adding Product Images
Place images in `static/images/` and reference in database.

## Troubleshooting

### Database Issues
Delete `database.db` and restart the app to reinitialize.

### Port Already in Use
Change the port in `config.py`:
```python
PORT = 5001  # or any other port
```

### Permission Errors
Ensure proper permissions:
```bash
chmod +x app.py
```

## Security Notes

- Change default passwords in production
- Use HTTPS in production
- Keep secret key secure
- Regular backups of database.db

## License

MIT License - Feel free to use and modify.

## Support

For issues or questions:
- Email: hello@bakeryerp.com
- Phone: (555) 123-4567

---

Made with ❤️ for bakeries everywhere!
