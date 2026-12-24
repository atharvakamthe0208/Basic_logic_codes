import sqlite3

con=sqlite3.connect("python51.db")
print("Database created!")

cur=con.cursor()

cur.execute("""

    create table if not exists student(
        id integer primary key,
        name text not null,
        age integer check(age>=18)
    )
""")

print("table created")

#inserting values 
# id=int(input("Enter your ID:"))
# name=input("Enter your name :")
# age=int(input("Enter your Age :"))
# cur.execute("""
#     insert into student(id,name,age) 
#     values (?,?,?) 
# """,(id,name,age))

# con.commit()
# print("values inserted!")

#cursor fetch all
cur.execute("""
        select * from student

""")
data=cur.fetchall()
for i in data:
    print(i)

print()
#fetch one 
id1=int(input("Enter id to access :"))
cur.execute("""
select * from student where id= ?
""",(id1,))

data=cur.fetchone()
print(data)

print()

#update
id2 = int(input("Enter ID to update: "))
name1 = input("Enter new name: ")

cur.execute("""
    update student set name=? where id=?   

""", (name1, id2))
con.commit()
print("Data updated ")


#delete 

id3 = int(input("Enter ID to delete: "))

cur.execute("""
    DELETE FROM student
    WHERE id = ?
""", (id3,))

con.commit()


