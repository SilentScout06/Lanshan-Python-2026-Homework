from abc import ABC,abstractmethod
class Person(ABC):
    def __init__(self,sid,name,age):
        self.sid = sid
        self.name = name
        self.age = age
    @abstractmethod
    def printInfo(self):
        print(self.sid)
        print(self.name)
        print(self.age)
if __name__=="__main__":
    pass
    # Person("x","y",18)
    # TypeError
