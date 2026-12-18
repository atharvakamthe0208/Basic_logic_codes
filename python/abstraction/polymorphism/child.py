from parent import parent
class child(parent):
    def show(self):
        super().show()
        print("This is child class ")


c1=child()
c1.show()

#parent.show(c1)


def add(a,b):
    print(a+b)
add(10,20)
    
def add(a,b,c):
    print(a+b+c)

add(10,20,30)