if __name__ == '__main__':
    nums=[1,2,3,4,5,6]
    squares=[n*n for n in nums]
    evens=[n for n in nums if not(n%2)]
    odds=[n for n in nums if (n%2)]
    print("evens:",evens)
    print("odds:",odds)
    print("squares:",squares)
    print("-------------------")
    scores=[88,92,79,95]
    print(len(scores))
    print(sum(scores))
    print(max(scores),min(scores))
    print(sorted(scores,reverse=True))
    print("--------------------")
    l1,l2=[1,2],[1,2]
    i1,i2=id(l1),id(l2)
    l1+=[3] # 原地修改,仍然是原来的列表对象
    l2=l2+[3] # 生成新列表,绑定到新对象
    print(id(l1)==i1,id(l2)==i2)
    print("--------------------")
    