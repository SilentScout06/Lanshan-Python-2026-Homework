if __name__ == '__main__':
    # file=open("test.txt","r",encoding="utf-8")

    # 写入单行
    with open('students.txt', 'w', encoding='utf-8') as file:
        file.write("张三,18\n")
    # 写入多行
    lines = ["张三,18\n", "李四,19\n"]
    with open('students.txt', 'a+', encoding='utf-8') as file:
        file.writelines(lines)
    # 读取整个文件
    with open("students.txt","r",encoding="utf-8") as file:
        content = file.read()
        print(content)
    # print(end="\n----------------\n")
    # 逐行读取：文件对象本身可迭代，最简洁
    with open("students.txt","r",encoding="utf-8") as file:
        for line in file:
            pass
            # print(line,end="")
