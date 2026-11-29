if __name__ == '__main__':
    dic={"name":"lsyu",
         "age":18,
         "province":"Guangdong"}
    print(dic["name"])
        # 访问：键不存在会报 KeyError
    print(dic.get("age"))
        # 访问：键不存在返回 None，更安全
    print("--------------")
    dic["age"]=19
    dic["job"]="Student"
    print(dic,len(dic),sep="\n\t")
    del dic["province"]
    print(dic,len(dic),sep="\n\t")
    print("---------------")
    print(dic.keys(),dic.values(),sep="\n")
    print("\n---------------遍历")
    for k,v in dic.items():
        print(f"{k}:{v}")