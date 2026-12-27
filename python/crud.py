from mysql1 import * 
cur=con.cursor()
def create():
    cur.execute("""

    create table if not exists student(
        id int primary key,
        name varchar(20) not null,
        age int check(age>=18)
    )
    """)

    print("table created")

def insert():
    id=int(input("Enter your ID:"))
    name=input("Enter your name :")
    age=int(input("Enter your Age :"))
    cur.execute("""
        insert into student(id,name,age) 
        values (%s,%s,%s) 
    """,(id,name,age))
    con.commit()
    print("values inserted!")

def display():
    cur.execute("""
        select * from student

    """)
    data=cur.fetchall()
    for i in data:
        print(i)

def update():
    id2 = int(input("Enter ID to update: "))
    name1 = input("Enter new name: ")

    cur.execute("""
        update student set name=%s where id=%s   

    """, (name1, id2))
    con.commit()
    print("Data updated ")

def delete():
    id3 = int(input("Enter ID to delete: "))

    cur.execute("""
        DELETE FROM student
        WHERE id = %s
    """, (id3,))

    con.commit()

def sorting():
    while True:
        ch=int(input("enter how you want to sort the students \n1.by ID \n2.by Name "))
        if ch==1:
            ch1=int(input("Enter in which order you want to sort \n1.ascending \n2.descending "))
            if ch1==1:
                cur.execute("select * from student order by id")
                data=cur.fetchall()
                for i in data:
                    print(i)
            elif ch1==2:
                cur.execute("select * from student order by id desc ")
                data=cur.fetchall()
                for i in data:
                   print(i)
            else :
                print("Invalid choice ")
        elif ch==2:
            ch2=int(input("Enter in which order you want to sort \n1.ascending \n2.descending "))
            if ch2==1:
                cur.execute("select * from student order by name")
                data=cur.fetchall()
                for i in data:
                    print(i)
            elif ch2==2:
                cur.execute("select * from student order by name desc ")
                data=cur.fetchall()
                for i in data:
                   print(i)
            else :
                print("Invalid choice ")       
        else :
            print("Invalid choice ")     
