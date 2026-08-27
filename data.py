import sqlite3

connection = sqlite3.connect('coffeeshop.db')
cursor = connection.cursor()

cursor.executescript("""
-- 1. Categories:
CREATE TABLE IF NOT EXISTS Categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(50) NOT NULL
);

-- 2. Products:
CREATE TABLE IF NOT EXISTS Products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(50) NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    image VARCHAR(200),
    category_id INTEGER,
    FOREIGN KEY (category_id) REFERENCES Categories(id)
);

-- 3. Shelves:
CREATE TABLE IF NOT EXISTS Shelves (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    position VARCHAR(5) NOT NULL UNIQUE,
    product_id INTEGER,
    stock INTEGER DEFAULT 10,
    FOREIGN KEY (product_id) REFERENCES Products(id)
);

-- 4. Users:
CREATE TABLE IF NOT EXISTS Users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(50) NOT NULL UNIQUE,
    balance DECIMAL(10, 2) DEFAULT 0.00
);

-- 5. Sales:
CREATE TABLE IF NOT EXISTS Sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    product_id INTEGER,
    date_time DATETIME DEFAULT CURRENT_TIMESTAMP,
    paid DECIMAL(10, 2),
    FOREIGN KEY (user_id) REFERENCES Users(id),
    FOREIGN KEY (product_id) REFERENCES Products(id)
);
""")

connection.commit()
connection.close()