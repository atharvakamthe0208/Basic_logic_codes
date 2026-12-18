from abc import ABC,abstractmethod

class A(ABC):
    @abstractmethod
    def show(self):
        print("I aM show ")