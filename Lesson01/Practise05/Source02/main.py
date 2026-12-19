import json

if __name__ == '__main__':
    data=[{"sid":"2026000001","name":"lsyu","age":18}]
    with open("student.json","w",encoding="utf-8") as file:
        json.dump(data,file,ensure_ascii=False,indent=2)
    with open("student.json","r",encoding="utf-8") as file:
        loaded=json.load(file)
    print(loaded[0]["name"])