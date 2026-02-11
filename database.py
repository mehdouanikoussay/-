"""
Bakery ERP System - Database Module
SQLite database initialization and helper functions
"""
import sqlite3
import os
from datetime import datetime, timedelta
from werkzeug.security import generate_password_hash
from config import DATABASE_PATH, PRODUCT_CATEGORIES, INVENTORY_TYPES, UNITS

def get_db_connection():
    """Get a database connection with row factory"""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_database():
    """Initialize the database with all tables and sample data"""
    # Remove existing database if it exists
    if os.path.exists(DATABASE_PATH):
        os.remove(DATABASE_PATH)
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Create users table
    cursor.execute('''
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT DEFAULT 'customer',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            is_active INTEGER DEFAULT 1
        )
    ''')
    
    # Create customers table
    cursor.execute('''
        CREATE TABLE customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            name TEXT NOT NULL,
            email TEXT UNIQUE,
            phone TEXT,
            address TEXT,
            credit_limit REAL DEFAULT 0,
            balance REAL DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Create suppliers table
    cursor.execute('''
        CREATE TABLE suppliers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            contact_person TEXT,
            email TEXT,
            phone TEXT,
            address TEXT,
            balance REAL DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create inventory_items table
    cursor.execute('''
        CREATE TABLE inventory_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            type TEXT NOT NULL,
            unit TEXT NOT NULL,
            quantity REAL DEFAULT 0,
            min_stock REAL DEFAULT 0,
            cost REAL DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create products table
    cursor.execute('''
        CREATE TABLE products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT,
            price REAL NOT NULL,
            cost REAL DEFAULT 0,
            image_path TEXT,
            is_active INTEGER DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create recipes/BOM table
    cursor.execute('''
        CREATE TABLE recipes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            inventory_item_id INTEGER NOT NULL,
            quantity_required REAL NOT NULL,
            FOREIGN KEY (product_id) REFERENCES products (id),
            FOREIGN KEY (inventory_item_id) REFERENCES inventory_items (id)
        )
    ''')
    
    # Create production_orders table
    cursor.execute('''
        CREATE TABLE production_orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            planned_qty INTEGER NOT NULL,
            actual_qty INTEGER DEFAULT 0,
            status TEXT DEFAULT 'pending',
            date DATE DEFAULT CURRENT_DATE,
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (product_id) REFERENCES products (id)
        )
    ''')
    
    # Create production_waste table
    cursor.execute('''
        CREATE TABLE production_waste (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            production_order_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            reason TEXT,
            recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (production_order_id) REFERENCES production_orders (id)
        )
    ''')
    
    # Create sales table
    cursor.execute('''
        CREATE TABLE sales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER,
            user_id INTEGER,
            date DATE DEFAULT CURRENT_DATE,
            total REAL DEFAULT 0,
            tax REAL DEFAULT 0,
            discount REAL DEFAULT 0,
            grand_total REAL DEFAULT 0,
            payment_method TEXT DEFAULT 'cash',
            payment_status TEXT DEFAULT 'pending',
            status TEXT DEFAULT 'completed',
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (customer_id) REFERENCES customers (id),
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Create sales_items table
    cursor.execute('''
        CREATE TABLE sales_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sale_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            qty INTEGER NOT NULL,
            price REAL NOT NULL,
            total REAL NOT NULL,
            FOREIGN KEY (sale_id) REFERENCES sales (id),
            FOREIGN KEY (product_id) REFERENCES products (id)
        )
    ''')
    
    # Create payments table (for customer payments)
    cursor.execute('''
        CREATE TABLE payments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER NOT NULL,
            sale_id INTEGER,
            amount REAL NOT NULL,
            payment_method TEXT NOT NULL,
            date DATE DEFAULT CURRENT_DATE,
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (customer_id) REFERENCES customers (id),
            FOREIGN KEY (sale_id) REFERENCES sales (id)
        )
    ''')
    
    # Create purchase_orders table
    cursor.execute('''
        CREATE TABLE purchase_orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            supplier_id INTEGER NOT NULL,
            user_id INTEGER,
            date DATE DEFAULT CURRENT_DATE,
            expected_date DATE,
            total REAL DEFAULT 0,
            tax REAL DEFAULT 0,
            grand_total REAL DEFAULT 0,
            status TEXT DEFAULT 'pending',
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (supplier_id) REFERENCES suppliers (id),
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Create purchase_items table
    cursor.execute('''
        CREATE TABLE purchase_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            purchase_id INTEGER NOT NULL,
            inventory_item_id INTEGER NOT NULL,
            qty REAL NOT NULL,
            price REAL NOT NULL,
            total REAL NOT NULL,
            FOREIGN KEY (purchase_id) REFERENCES purchase_orders (id),
            FOREIGN KEY (inventory_item_id) REFERENCES inventory_items (id)
        )
    ''')
    
    # Create supplier_payments table
    cursor.execute('''
        CREATE TABLE supplier_payments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            supplier_id INTEGER NOT NULL,
            purchase_id INTEGER,
            amount REAL NOT NULL,
            payment_method TEXT NOT NULL,
            date DATE DEFAULT CURRENT_DATE,
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (supplier_id) REFERENCES suppliers (id),
            FOREIGN KEY (purchase_id) REFERENCES purchase_orders (id)
        )
    ''')
    
    # Create stock_movements table
    cursor.execute('''
        CREATE TABLE stock_movements (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            inventory_item_id INTEGER NOT NULL,
            type TEXT NOT NULL,
            quantity REAL NOT NULL,
            reference_type TEXT,
            reference_id INTEGER,
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (inventory_item_id) REFERENCES inventory_items (id)
        )
    ''')
    
    # Create cart table (for customer portal)
    cursor.execute('''
        CREATE TABLE cart (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            qty INTEGER NOT NULL DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id),
            FOREIGN KEY (product_id) REFERENCES products (id)
        )
    ''')
    
    # Insert default admin user
    admin_hash = generate_password_hash('admin123')
    cursor.execute('''
        INSERT INTO users (username, email, password_hash, role)
        VALUES (?, ?, ?, ?)
    ''', ('admin', 'admin@bakeryerp.com', admin_hash, 'admin'))
    
    # Insert sample users
    sample_users = [
        ('manager', 'manager@bakeryerp.com', generate_password_hash('manager123'), 'manager'),
        ('cashier', 'cashier@bakeryerp.com', generate_password_hash('cashier123'), 'cashier'),
        ('customer1', 'customer1@email.com', generate_password_hash('customer123'), 'customer'),
    ]
    cursor.executemany('''
        INSERT INTO users (username, email, password_hash, role)
        VALUES (?, ?, ?, ?)
    ''', sample_users)
    
    # Insert sample customers
    cursor.execute('''
        INSERT INTO customers (user_id, name, email, phone, address, credit_limit)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (4, 'John Doe', 'customer1@email.com', '(555) 111-2222', '456 Customer Ave', 500))
    
    # Insert sample suppliers
    suppliers = [
        ('Flour Mill Co.', 'John Smith', 'orders@flourmill.com', '(555) 222-3333', '789 Industrial Rd', 0),
        ('Dairy Fresh Ltd.', 'Mary Johnson', 'sales@dairyfresh.com', '(555) 333-4444', '321 Farm Way', 0),
        ('Sugar & Spices', 'Robert Brown', 'contact@sugarspices.com', '(555) 444-5555', '654 Spice Lane', 0),
        ('Baking Supplies Inc.', 'Lisa Davis', 'info@bakingsupplies.com', '(555) 555-6666', '987 Supply St', 0),
    ]
    cursor.executemany('''
        INSERT INTO suppliers (name, contact_person, email, phone, address, balance)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', suppliers)
    
    # Insert inventory items
    inventory_items = [
        ('All-Purpose Flour', 'raw_material', 'kg', 500, 50, 2.5),
        ('Whole Wheat Flour', 'raw_material', 'kg', 200, 30, 3.0),
        ('Sugar', 'raw_material', 'kg', 150, 25, 2.0),
        ('Butter', 'raw_material', 'kg', 100, 20, 8.0),
        ('Eggs', 'raw_material', 'dozen', 50, 10, 4.5),
        ('Milk', 'raw_material', 'l', 80, 15, 3.5),
        ('Yeast', 'raw_material', 'g', 5000, 500, 0.05),
        ('Salt', 'raw_material', 'kg', 50, 10, 1.0),
        ('Chocolate', 'raw_material', 'kg', 30, 5, 15.0),
        ('Vanilla Extract', 'raw_material', 'ml', 500, 100, 0.5),
        ('Baking Powder', 'raw_material', 'g', 2000, 200, 0.03),
        ('Cinnamon', 'raw_material', 'g', 500, 100, 0.1),
        ('Bread Bags', 'packaging', 'pc', 1000, 200, 0.1),
        ('Cake Boxes', 'packaging', 'pc', 200, 50, 1.5),
        ('Paper Bags', 'packaging', 'pc', 500, 100, 0.2),
    ]
    cursor.executemany('''
        INSERT INTO inventory_items (name, type, unit, quantity, min_stock, cost)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', inventory_items)
    
    # Insert sample products
    products = [
        ('Sourdough Bread', 'bread', 'Traditional sourdough bread with crispy crust', 6.99, 3.5, 'bread_sourdough.jpg'),
        ('Whole Wheat Bread', 'bread', 'Healthy whole wheat bread', 5.99, 3.0, 'bread_wheat.jpg'),
        ('White Bread', 'bread', 'Classic white sandwich bread', 4.99, 2.5, 'bread_white.jpg'),
        ('French Baguette', 'bread', 'Authentic French baguette', 3.99, 2.0, 'bread_baguette.jpg'),
        ('Rye Bread', 'bread', 'Hearty rye bread', 5.49, 3.0, 'bread_rye.jpg'),
        ('Plain Croissant', 'croissant', 'Buttery flaky croissant', 2.99, 1.5, 'croissant_plain.jpg'),
        ('Chocolate Croissant', 'croissant', 'Croissant filled with chocolate', 3.49, 1.8, 'croissant_chocolate.jpg'),
        ('Almond Croissant', 'croissant', 'Croissant with almond filling', 3.99, 2.0, 'croissant_almond.jpg'),
        ('Chocolate Cake', 'cake', 'Rich chocolate layer cake', 24.99, 15.0, 'cake_chocolate.jpg'),
        ('Vanilla Cake', 'cake', 'Classic vanilla cake with frosting', 22.99, 14.0, 'cake_vanilla.jpg'),
        ('Cheesecake', 'cake', 'Creamy New York style cheesecake', 28.99, 18.0, 'cake_cheesecake.jpg'),
        ('Red Velvet Cake', 'cake', 'Red velvet with cream cheese frosting', 26.99, 16.0, 'cake_redvelvet.jpg'),
        ('Apple Danish', 'pastry', 'Apple-filled Danish pastry', 3.99, 2.0, 'pastry_apple.jpg'),
        ('Cream Puff', 'pastry', 'Pastry filled with vanilla cream', 2.49, 1.2, 'pastry_creampuff.jpg'),
        ('Fruit Tart', 'pastry', 'Fresh fruit tart with custard', 4.99, 2.5, 'pastry_fruittart.jpg'),
        ('Chocolate Chip Cookie', 'cookie', 'Classic chocolate chip cookie', 1.99, 0.8, 'cookie_chocolatechip.jpg'),
        ('Oatmeal Raisin Cookie', 'cookie', 'Chewy oatmeal raisin cookie', 1.99, 0.8, 'cookie_oatmeal.jpg'),
        ('Sugar Cookie', 'cookie', 'Decorated sugar cookie', 2.49, 1.0, 'cookie_sugar.jpg'),
        ('Macaron', 'cookie', 'French macaron (assorted flavors)', 2.99, 1.5, 'cookie_macaron.jpg'),
        ('Blueberry Muffin', 'muffin', 'Moist blueberry muffin', 3.49, 1.8, 'muffin_blueberry.jpg'),
        ('Chocolate Muffin', 'muffin', 'Double chocolate muffin', 3.49, 1.8, 'muffin_chocolate.jpg'),
        ('Banana Nut Muffin', 'muffin', 'Banana muffin with walnuts', 3.49, 1.8, 'muffin_banana.jpg'),
        ('Glazed Donut', 'donut', 'Classic glazed donut', 1.99, 0.9, 'donut_glazed.jpg'),
        ('Chocolate Donut', 'donut', 'Chocolate frosted donut', 2.29, 1.0, 'donut_chocolate.jpg'),
        ('Jelly Donut', 'donut', 'Donut filled with jelly', 2.49, 1.2, 'donut_jelly.jpg'),
    ]
    cursor.executemany('''
        INSERT INTO products (name, category, description, price, cost, image_path)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', products)
    
    # Insert sample recipes (BOM)
    recipes = [
        # Sourdough Bread (product_id=1)
        (1, 1, 0.5),  # Flour
        (1, 6, 0.3),  # Milk
        (1, 7, 10),   # Yeast
        (1, 8, 0.01), # Salt
        # Whole Wheat Bread (product_id=2)
        (2, 2, 0.5),  # Whole Wheat Flour
        (2, 6, 0.3),  # Milk
        (2, 7, 10),   # Yeast
        (2, 8, 0.01), # Salt
        # Plain Croissant (product_id=6)
        (6, 1, 0.3),  # Flour
        (6, 4, 0.15), # Butter
        (6, 5, 0.5),  # Eggs
        (6, 7, 5),    # Yeast
        # Chocolate Cake (product_id=9)
        (9, 1, 0.4),   # Flour
        (9, 3, 0.3),   # Sugar
        (9, 4, 0.2),   # Butter
        (9, 5, 0.75),  # Eggs
        (9, 9, 0.15),  # Chocolate
        (9, 10, 5),    # Vanilla
    ]
    cursor.executemany('''
        INSERT INTO recipes (product_id, inventory_item_id, quantity_required)
        VALUES (?, ?, ?)
    ''', recipes)
    
    # Insert sample sales
    cursor.execute('''
        INSERT INTO sales (customer_id, user_id, date, total, tax, grand_total, payment_method, payment_status)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', (1, 3, datetime.now().strftime('%Y-%m-%d'), 25.96, 2.08, 28.04, 'cash', 'paid'))
    
    # Insert sample sale items
    sale_items = [
        (1, 1, 2, 6.99, 13.98),  # 2 Sourdough
        (1, 6, 4, 2.99, 11.96),  # 4 Croissants
    ]
    cursor.executemany('''
        INSERT INTO sales_items (sale_id, product_id, qty, price, total)
        VALUES (?, ?, ?, ?, ?)
    ''', sale_items)
    
    # Insert sample purchase order
    cursor.execute('''
        INSERT INTO purchase_orders (supplier_id, user_id, date, total, grand_total, status)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (1, 1, datetime.now().strftime('%Y-%m-%d'), 625.0, 625.0, 'completed'))
    
    # Insert sample purchase items
    purchase_items = [
        (1, 1, 100, 2.5, 250),   # 100kg Flour
        (1, 2, 50, 3.0, 150),    # 50kg Whole Wheat Flour
        (1, 3, 50, 2.0, 100),    # 50kg Sugar
        (1, 4, 25, 8.0, 200),    # 25kg Butter
    ]
    cursor.executemany('''
        INSERT INTO purchase_items (purchase_id, inventory_item_id, qty, price, total)
        VALUES (?, ?, ?, ?, ?)
    ''', purchase_items)
    
    # Insert sample production order
    cursor.execute('''
        INSERT INTO production_orders (product_id, planned_qty, actual_qty, status, date)
        VALUES (?, ?, ?, ?, ?)
    ''', (1, 50, 48, 'completed', datetime.now().strftime('%Y-%m-%d')))
    
    # Insert sample stock movements
    stock_movements = [
        (1, 'in', 100, 'purchase', 1, 'Initial stock purchase'),
        (2, 'in', 50, 'purchase', 1, 'Initial stock purchase'),
        (1, 'out', 10, 'production', 1, 'Used in production'),
    ]
    cursor.executemany('''
        INSERT INTO stock_movements (inventory_item_id, type, quantity, reference_type, reference_id, notes)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', stock_movements)
    
    conn.commit()
    conn.close()
    print("Database initialized successfully!")

def get_stats():
    """Get dashboard statistics"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Today's sales
    cursor.execute('''
        SELECT COALESCE(SUM(grand_total), 0) as total 
        FROM sales 
        WHERE date = date('now')
    ''')
    today_sales = cursor.fetchone()['total']
    
    # Total sales this month
    cursor.execute('''
        SELECT COALESCE(SUM(grand_total), 0) as total 
        FROM sales 
        WHERE strftime('%Y-%m', date) = strftime('%Y-%m', 'now')
    ''')
    month_sales = cursor.fetchone()['total']
    
    # Low stock items
    cursor.execute('''
        SELECT COUNT(*) as count 
        FROM inventory_items 
        WHERE quantity <= min_stock
    ''')
    low_stock = cursor.fetchone()['count']
    
    # Total products
    cursor.execute('SELECT COUNT(*) as count FROM products WHERE is_active = 1')
    total_products = cursor.fetchone()['count']
    
    # Pending orders
    cursor.execute('''
        SELECT COUNT(*) as count 
        FROM production_orders 
        WHERE status = 'pending'
    ''')
    pending_orders = cursor.fetchone()['count']
    
    # Total customers
    cursor.execute('SELECT COUNT(*) as count FROM customers')
    total_customers = cursor.fetchone()['count']
    
    # Customer balances
    cursor.execute('SELECT COALESCE(SUM(balance), 0) as total FROM customers')
    customer_balances = cursor.fetchone()['total']
    
    # Supplier balances
    cursor.execute('SELECT COALESCE(SUM(balance), 0) as total FROM suppliers')
    supplier_balances = cursor.fetchone()['total']
    
    conn.close()
    
    return {
        'today_sales': today_sales,
        'month_sales': month_sales,
        'low_stock': low_stock,
        'total_products': total_products,
        'pending_orders': pending_orders,
        'total_customers': total_customers,
        'customer_balances': customer_balances,
        'supplier_balances': supplier_balances
    }

if __name__ == '__main__':
    init_database()
