if __name__ == '__main__':
    try:
        age=int(input("请输入年龄: "))
        print(f"你已经 {age} 岁了")
    except ValueError as e:
        print(f"输入的不是整数!\n{e}")
    """"""
    try:
        num=int(input("请输入一个整数: "))
        res=10/num
        print(res)
    except ValueError as e:
        print(f"输入的不是整数!\n{e}")
    except ZeroDivisionError as e:
        print(f"除数不能为 0!\n{e}")