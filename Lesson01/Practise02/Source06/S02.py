if __name__ == "__main__":
    d1,d2={"a":1},{"b":2}
    print(d1|d2) # 字典合并 {'a': 1, 'b': 2}
    d1.update(d2) # 用 update 合并，就地修改 d1
    print(d1) # 用 update 合并，就地修改 d1,显示同上
    print("-----------------------")
    for k,_ in d1.items():
        print(k,d1[k],sep=",",end=" | ")
    print()
    for k in list(d1.keys()):
        print(k,d1[k],sep=",",end=" | ")
    print()
    for k in d1.keys():
        print(k,d1[k],sep=",",end=" | ")
    print()
    for k in list(d1.keys()):
        if d1[k]==1:
            del d1[k]
    print(d1)
    print("\n-----------------------")
