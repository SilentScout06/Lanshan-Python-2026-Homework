class Student:
    def __init__(self,sid,name):
        self.sid=sid
        self.name=name
    def __eq__(self,other):
        if not isinstance(other,Student):
            return NotImplemented
        return self.sid==other.sid
    def __hash__(self):
        return hash(self.sid)
if __name__=="__main__":
    p = Student("2026000000", "laisiyu")
    print(Student("2026000000","Lsyu")==p)
    s=set()
    s.add(p)
    print(p in s)
    d=dict()
    d[p]="student1"
    print(d[p], p in d)