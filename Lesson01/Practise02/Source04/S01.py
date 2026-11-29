import copy
if __name__ == '__main__':
    ls=[1,2,3,4,5]
    print("l[0]:",ls[0])
    # print("l[5]:",ls[5]) #fail:list index out of range
    ls[0]=100
    print("l[0]:",ls[0])
    print("l[1:3]:",ls[1:3]) # 左闭右开

    ls.append(6) # 添加元素
    print("ls.append(6)",ls)
    ls.extend([7,8]) # 添加列表
    print("ls.extend([7,8])",ls)
    print("-------------------")
    ls=[1,2,3,4,5]
    lsb=ls.copy()
    lsb.append(6)
    print("ls",ls,"\nlsb:",lsb)
    print("--------------------")
