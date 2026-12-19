def get_add_sub_sum(a,b):
    return a+b,a-b
def get_mul(a:int,b:int) -> int:
    return a*b
def greet(name:str) -> str:
    return f"Hello {name}"
if __name__ == '__main__':
    res=get_add_sub_sum(30,14)
    print(res,type(res))
    x ,y=res
    print(x,y)
    print("----------------")
    mul_ans: int=get_mul(3,42)
    print(mul_ans)
    print(greet("lsyu"))
