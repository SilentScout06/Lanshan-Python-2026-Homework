if __name__ == '__main__':
    s="hello world"
    print(s+"!")
    print("len(s):",len(s))
    print("s[0]:",s[0],"  s[-1]:",s[-1]) # h d
    print("s[0:5]:",s[0:5],"\n") # hello

    print("s.find(\"world\"):",
        s.find("world")) # 查找子串
    print("s.replace(\"world\",\"python\"):",
        s.replace("world","python")) # 替换
    print("s.split(\' \')",s.split(' '))
        # 分割,返回列表
    print("s.upper()",s.upper(),
        "  s.lower()",s.lower()) # 大小写转换
    print("s.isalnum()",s.isalnum())
    #包含一个字符且所有字符都是字母或数字时返回 True，否则返回 False。
    print("(\" \"+s+\" \").strip()",(" "+s+" ").strip())
    # 去除首尾空白
    print("s.startswith(\"hello\")",
          s.startswith("hello")) # 判断开头
    print("-----------------")
    name="Alice"
    age=19
    print(f"{name} is {age} years old\n")
    text=b"\x48\x65\x6c\x6c\x6f" # hello
    print(text,"\n")