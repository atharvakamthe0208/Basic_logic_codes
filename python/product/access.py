class demo:
    def __init__(self,name,age,passw):
        self.name=name
        self._age=age
        self.__pass=passw

    def getpwd(self):
        print(self.__passw)

    def setpwd(self):
        newpass=input("Enter new password :")
        self.__passw=newpass
        print("pwd Updated !")

    def __privatemethod(self):
        print("i am private method")

    def callprivate(self):
        return self.__privatemethod()

obj=demo("ram",34,"ram@123")

print(obj.name,obj._age)
# obj.getpwd()
# obj.setpwd()

obj.callprivate()

class test(demo):
    pass

t=test("sita",56,"sita@212")
print(t._age)
print(t)
