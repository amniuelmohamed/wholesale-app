import sqlite3
from database.category_repo import CategoryRepository
from database.product_repo import ProductRepository

class Database:
   def __init__(self, db_name):
      self._conn = sqlite3.connect(db_name)
      self._conn.row_factory = sqlite3.Row
      self._cursor = self._conn.cursor()
      self._cursor.execute("PRAGMA foreign_keys = ON")
      
      self.categories = CategoryRepository(self._conn, self._cursor)
      self.products = ProductRepository(self._conn, self._cursor)
      
   def create_tables(self):
      categories_query = """
         CREATE TABLE IF NOT EXISTS categories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            description TEXT
         )
      """
      
      products_query = """
         CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sku TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            description TEXT,
            category_id INTEGER NOT NULL,
            price_per_kg REAL NOT NULL,
            visible_to TEXT NOT NULL,
            selling_unit TEXT DEFAULT 'kg',
            approximate_weight_kg REAL DEFAULT 1,
            active INTEGER DEFAULT 1,
            FOREIGN KEY (category_id) REFERENCES categories(id)
         )
      """
      
      client_roles_query = """
         CREATE TABLE IF NOT EXISTS client_roles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            slug TEXT UNIQUE NOT NULL,
            description TEXT,
            default_delivery_days TEXT NOT NULL
         )
      """
      
      employee_roles_query = """
         CREATE TABLE IF NOT EXISTS employee_roles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            permissions TEXT NOT NULL
         )
      """
      
      users_query = """
         CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
         )
      """
      
      addresses_query = """
         CREATE TABLE IF NOT EXISTS addresses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            street TEXT NOT NULL,
            number INTEGER NOT NULL,
            zip_code INTEGER NOT NULL,
            city TEXT NOT NULL,
            country TEXT NOT NULL
         )
      """
      
      clients_query = """
         CREATE TABLE IF NOT EXISTS clients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            client_role_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            billing_address_id INTEGER NOT NULL,
            shipping_address_id INTEGER NOT NULL,
            company_name TEXT NOT NULL,
            vat_number TEXT NOT NULL,
            contact_name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT NOT NULL,
            delivery_days TEXT NOT NULL,
            discount_percentage INTEGER DEFAULT 0,
            FOREIGN KEY (client_role_id) REFERENCES client_roles(id),
            FOREIGN KEY (user_id) REFERENCES users(id),
            FOREIGN KEY (billing_address_id) REFERENCES addresses(id),
            FOREIGN KEY (shipping_address_id) REFERENCES addresses(id)
         )
      """
      
      employees_query = """
         CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            employee_role_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            FOREIGN KEY (employee_role_id) REFERENCES employee_roles(id),
            FOREIGN KEY (user_id) REFERENCES users(id)
         )
      """
      
      favorites_query = """
         CREATE TABLE IF NOT EXISTS favorites (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            client_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            FOREIGN KEY (client_id) REFERENCES clients(id),
            FOREIGN KEY (product_id) REFERENCES products(id)
         )
      """
      
      orders_query = """
         CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            client_id INTEGER NOT NULL,
            delivery_date TEXT NOT NULL,
            estimated_total REAL DEFAULT 0,
            final_total REAL DEFAULT 0,
            notes TEXT,
            status TEXT DEFAULT 'pending',
            FOREIGN KEY (client_id) REFERENCES clients(id)
         )
      """
      
      order_items_query = """
         CREATE TABLE IF NOT EXISTS order_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER DEFAULT 1,
            FOREIGN KEY (order_id) REFERENCES orders(id),
            FOREIGN KEY (product_id) REFERENCES products(id)
         )
      """
      
      self._cursor.execute(categories_query)
      self._cursor.execute(products_query)
      self._cursor.execute(client_roles_query)
      self._cursor.execute(employee_roles_query)
      self._cursor.execute(users_query)
      self._cursor.execute(addresses_query)
      self._cursor.execute(clients_query)
      self._cursor.execute(employees_query)
      self._cursor.execute(favorites_query)
      self._cursor.execute(orders_query)
      self._cursor.execute(order_items_query)
      self._conn.commit()


   def close(self):
      self._conn.close()