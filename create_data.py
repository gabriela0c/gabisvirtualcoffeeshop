import sqlite3

connection = sqlite3.connect('coffeeshop.db')
cursor = connection.cursor()

cursor.executescript("""
INSERT INTO Categories (name) VALUES ('boissons');
INSERT INTO Categories (name) VALUES ('salé');
INSERT INTO Categories (name) VALUES ('sucré');
""")

cursor.executescript("""
-- Boissons
INSERT INTO Products (name, price, image, category_id) VALUES ('iced vanilla latte', 15.00, 'vanilla.png', 1);
INSERT INTO Products (name, price, image, category_id) VALUES ('iced matcha latte', 16.00, 'matcha.png', 1);
INSERT INTO Products (name, price, image, category_id) VALUES ('iced strawberry latte', 10.00, 'strawberry.png', 1);

-- Salé 
INSERT INTO Products (name, price, image, category_id) VALUES ('croissant', 13.00, 'croissant.png', 2);
INSERT INTO Products (name, price, image, category_id) VALUES ('croque monsieur', 14.00, 'croque.png', 2);
INSERT INTO Products (name, price, image, category_id) VALUES ('quiche', 10.00, 'quiche.png', 2);

-- Sucré
INSERT INTO Products (name, price, image, category_id) VALUES ('tartelette', 10.00, 'tarte.png', 3);
INSERT INTO Products (name, price, image, category_id) VALUES ('eclair', 8.00, 'eclair.png', 3);
INSERT INTO Products (name, price, image, category_id) VALUES ('choux', 5.00, 'choux.png', 3);
""")

cursor.executescript("""
INSERT INTO Shelves (position, product_id, stock) VALUES ('A1', 1, 10);
INSERT INTO Shelves (position, product_id, stock) VALUES ('A2', 2, 10);
INSERT INTO Shelves (position, product_id, stock) VALUES ('A3', 3, 10);
INSERT INTO Shelves (position, product_id, stock) VALUES ('B1', 4, 10);
INSERT INTO Shelves (position, product_id, stock) VALUES ('B2', 5, 10);
INSERT INTO Shelves (position, product_id, stock) VALUES ('B3', 6, 10);
INSERT INTO Shelves (position, product_id, stock) VALUES ('C1', 7, 10);
INSERT INTO Shelves (position, product_id, stock) VALUES ('C2', 8, 10);
INSERT INTO Shelves (position, product_id, stock) VALUES ('C3', 9, 10);
""")

connection.commit()
connection.close()