if __name__ == '__main__':
    s={1,2,3,4,2,3}
    print(s)
    s.add(5)
    s.remove(1) # 删除元素，不存在会报错
    s.discard(10)  # 删除元素，不存在也不报错
    print(s)
    del s
    print("------------------")
    a,b={1,2,3},{2,3,4,5}
    print("a|b",a|b) # 并集{1, 2, 3, 4, 5}
    print("a&b",a&b) # 交集{2, 3}
    print("a-b",a-b) # 差集{1}
    print("a^b",a^b) # a&b 补集
    print("1 in a",(1 in a))
    print("6 in b",(6 in b))
    print("-------------------")
    nums=[1,2,2,3,3,3]
    nums=list(set(nums))
    print(nums)
    print("--------------------")
