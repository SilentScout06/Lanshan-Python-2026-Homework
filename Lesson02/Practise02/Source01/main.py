# import string
class Student:
    count = 0
    def __init__(self,sid,name,age):
        self.sid = sid
        self.name = name
        self.age = age
        Student.count += 1
    def describe(self):
        # 实例方法
        return f"{self.name}, {self.age}岁"

    @classmethod
    def from_csv_line(cls,line):
        sid,name,age = line.strip().split(',')
        return cls(sid,name,int(age))
class GradStudent(Student):
    pass
if __name__ == '__main__':
    s=Student.from_csv_line("2026000001,Lsyu,18")
    print(s.describe(),end=" id:")
    print(s.count,end="\n-------------\n")
    g=GradStudent.from_csv_line("20250003,Bob,24")
    print(type(g).__name__)