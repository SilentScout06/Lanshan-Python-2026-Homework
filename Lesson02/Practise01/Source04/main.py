class Person:
    def __init__(self,sid,name,age):
        self.sid = sid
        self.name = name
        self.age = age
    def describe(self):
        return f"{self.name}是{self.age}岁"
class Student(Person):
    def __init__(self,sid,name,age,major="未知"):
        super().__init__(sid,name,age)
            # 调用父类构造方法
        self.major = major
            # 子类新增属性
    def describe(self): # 重写 父类方法
        return f"学生{self.name}, 专业{self.major}"
class Teacher(Person):
    def __init__(self,sid,name,age,title="讲师"):
        super().__init__(sid,name,age)
        self.title = title
    def describe(self):
        return f"教师{self.name}, 职称{self.title}"
if __name__ == "__main__":
    people=[
        Student("2026000001","Alice",18,"Computer Science"),
        Teacher("T001","Bob",40,"Professor"),
    ]
    for p in people:
        print(p.describe())