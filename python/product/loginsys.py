
import random
import time

class loginsystem:

    def __init__(self, name, password):
        self.name = name
        self.__password = password

    def login(self):
        cnt = 0

        while cnt < 3:
            name = input("Enter your username: ")
            password = int(input("Enter your password: "))

            if self.name == name and self.__password == password:
                print("Login successful!")
                return
            else:
                cnt += 1
                print("Invalid credentials!")

        choice = input("Do you want OTP login (y/n)? ")

        if choice.lower() == 'y':
            self.otplogin()
        else:
            print("Okay, no problem!")

    def setupdatepass(self):

        oldpass = int(input("Enter old password: "))

        if self.__password == oldpass:
            newpass = int(input("Enter new password: "))
            self.__password = newpass
            print("Password updated successfully!")
        else:
            print("Password not matched!")

    def otplogin(self):

        otp = random.randint(100000, 999999)

        start_time = time.time()

        print("Your OTP is:", otp)

        userotp = int(input("Enter OTP: "))

        end_time = time.time()

        if end_time - start_time > 60:
            print("OTP expired!")
        elif userotp == otp:
            print("OTP Login successful!")
        else:
            print("Invalid OTP!")


obj = loginsystem("ram", 1234)

obj.login()
# obj.setupdatepass()
