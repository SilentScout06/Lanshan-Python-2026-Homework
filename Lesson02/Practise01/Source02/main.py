class Student:
    def __init__(self,sid,name):
        self._sid=sid # 受保护
        # 内部使用，约定上不该从外面碰
        self.name=name
        self.__score=0 # 私有
        # 外部不能直接访问，只能通过类提供的公有方法操作
    @property # 定义“读取”行为
    def score(self):
        # 可以像访问变量一样访问方法，不需要加括号
        return self.__score # 只读,

    @score.setter # 定义“赋值”行为
    def score(self,value):
        if not 0<=value<=100:
            raise ValueError(f"成绩必须在0~100,收到{value}")
        self.__score=value
if __name__=="__main__":
    s1=Student("2026000001","Alice")
    s1.score=95
    print(s1.score)
#   print(s1.score())