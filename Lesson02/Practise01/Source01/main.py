class Student:
    school="CQUPT"
    id=0
    def __init__(self,sid,name,age):
        self.sid = sid
        self.name = name
        self.age = age
        Student.id+=1
        # 写类属性一律用 `类名.x`。**

    def set_age(self,age):
        if not isinstance(age,int) or not 0<age<=150:
            raise ValueError("年龄必须是 0-150 的整数")
        self.age = age
    def describe(self):
        return f"{self.sid}, {self.name}, {self.age}岁"
if __name__ == '__main__':
    s1=Student("2026000001","Alice",18)
    s2=Student("2026000002","Bob",19)
    print(s1.describe()) # Student.describe(s1)
    print(s2.describe())
    print(s1.school,s2.school)
    # 读类属性 `self.x` 和 `类名.x` 都行，
