
from crud import *
from mysql1 import *

while True:
    print("\nWelcome to CRUD Operations")
    print("""
    1. Create
    2. Insert
    3. Display
    4. Update
    5. Delete
    6.sorting
    7. Exit
    """)

    ch = int(input("Enter Your Choice: "))

    if ch == 1:
        create()

    elif ch == 2:
        insert()

    elif ch == 3:
        display()

    elif ch == 4:
        update()

    elif ch == 5:
        delete()
    elif ch==6:
        sorting()
    elif ch == 7:
        print("Thank you!!")
        break

    else:
        print("Invalid choice!")
