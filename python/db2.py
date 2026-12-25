import sqlite3

con=sqlite3.connect("product.db")
print("Database created!")

cur=con.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS product(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name VARCHAR(100) NOT NULL,
        price DECIMAL(10,2) NOT NULL,
        qty INTEGER NOT NULL,
        mfg DATE,
        exp DATE
    )
""")
print("Table created")
con.commit()

id=int(input("Enter your ID:"))
name=input("Enter Product name :")
pri=float(input("Enter product price :"))
qyt=int(input("Enter Quantity :"))
mfg = input("Enter manufacturing date (YYYY-MM-DD): ")
expiry = input("Enter expiry date (YYYY-MM-DD): ")

cur.execute("""
             insert into product(name,price,qty,mfg,exp)
    values(?,?,?,?,?)
 """,(name,pri,qyt,mfg,expiry))

print("Values inserted")
con.commit()

#display all products 
cur.execute("""
            select * from product


""")
data=cur.fetchall()
for i in data:
    print(i)

#display product details using product id
cur.execute("""
            select * from product where id=1


""")
data=cur.fetchall()
print(data)


#update the price of a particular product
id2 = int(input("Enter ID to update: "))
name1 = input("Enter new name: ") 
cur.execute(""" 
    update product set price=? where id=?

""",(p,id1))