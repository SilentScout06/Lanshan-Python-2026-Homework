class Student:
    def __init__(self,sid,name):
        self.sid=sid
        self.name=name
    def __str__(self):
        # 给用户看：print() 时调用
        return f"{self.sid}-{self.name}"
    def __repr__(self):
        # 给开发者看：调试、容器里显示时调用
        return f"Student(sid={self.sid!r}, name={self.name!r})"
        # !r 字符串会带上引号
if __name__=="__main__":
    s=Student("20250001","Alice")
    print(s)
        # 20250001-Alice
    print(repr(s))
        # Student(sid='20250001', name='Alice')
    print([s]) # 列表里用 __repr__
        # [Student(sid='20250001', name='Alice')]