from dataclasses import dataclass,field
@dataclass
class Course:
    code: str
    name: str
    teacher: str = "待定"
    tags: list = field(default_factory=list)
if __name__=="__main__":
    c=Course("CS101","程序设计")
    # 会自动生成 __init__,__repr__,__eq__`
    print(c)