import sqlite3

def finish_sale(client_name, product_name):
    connection = sqlite3.connect('coffeeshop.db')
    cursor = connection.cursor()

    print(f"\n selling {product_name} for {client_name}!")

    cursor.execute("SELECT id, balance FROM Users WHERE name = ?", (client_name,))
    user = cursor.fetchone()

    if not user:
        print("user error")
        return

    user_id = user[0]
    balance = user[1]

    cursor.execute("SELECT id, price FROM Products WHERE name = ?", (product_name,))
    product = cursor.fetchone()

    if not product:
        print("product error")
        return

    product_id = product[0]
    price = product[1]

    cursor.execute("SELECT id, stock FROM Shelves WHERE product_id = ?", (product_id,))
    shelf = cursor.fetchone()

    if not shelf:
        print("shelf error")
        return

    shelf_id = shelf[0]
    stock = shelf[1]

    if stock<=0:
        print("no products left on stock!")
        return
    if balance<price:
        print("not enough balance!")
        return

    try:
        cursor.execute("UPDATE Users SET balance = balance - ? WHERE id = ?", (price, user_id))
        cursor.execute("UPDATE Shelves SET stock = stock - 1 WHERE id = ?", (shelf_id,))
        cursor.execute("INSERT INTO Sales (user_id, product_id, paid) VALUES (?, ?, ?)", (user_id, product_id, price))

        connection.commit()

        new_balance = balance - price
        print(f"sale completed!")
        print(f"new balance: $ {new_balance:.2f}")

    except Exception as e:
        connection.rollback()
        print(f"error {e}")

    connection.close()

connection_test = sqlite3.connect('coffeeshop.db')
connection_test.execute("INSERT OR IGNORE INTO Users (name, balance) VALUES ('Gabi', 50.00)")
connection_test.commit()
connection_test.close()

finish_sale('Gabi', 'iced matcha latte')

    