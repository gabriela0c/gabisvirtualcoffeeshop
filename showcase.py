import sqlite3

connection = sqlite3.connect('coffeeshop.db')
cursor = connection.cursor()

cursor.execute("""
    SELECT
        Shelves.position,
        Products.name,
        Products.price,
        Categories.name,
        Shelves.stock
    FROM Shelves
    JOIN Products ON Shelves.product_id = Products.id
    JOIN Categories ON Products.category_id = Categories.id
    ORDER BY Shelves.position;
""")

itens_showcase = cursor.fetchall();

print("Gabi's virtual Coffeeshop!")
print("position | product                | price   | category | stock")

for item in itens_showcase:
    position = item[0]
    name = item[1]
    price = item[2]
    category = item[3]
    stock = item[4]

    print(f"  [{position}]  | {name:<22} | $ {price:<5.2f} | {category:<9} | {stock} unid.")

print("\n")

connection.close()