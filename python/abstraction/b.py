from a import A
class B(A):
    def show(self):
        super().show()
        print("i am child class ")

b=B()
b.show()