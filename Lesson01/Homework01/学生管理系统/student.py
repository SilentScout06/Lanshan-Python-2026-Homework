def add_student(students: list[dict], sid: str, name: str, age: int) -> None:
    students.append({"sid": sid, "name": name, "age": age})


def find_student(students: list[dict], sid: str) -> dict | None:
    for s in students:
        if s["sid"] == sid:
            return s
    return None


def delete_student(students: list[dict], sid: str) -> bool:
    s = find_student(students, sid)
    if s is None:
        return False
    students.remove(s)
    return True


def update_student(students: list[dict], sid: str, **kwargs) -> bool:
    s = find_student(students, sid)
    if s is None:
        return False
    s.update(kwargs)          # 只改传进来的字段
    return True

def statistic_student(students: list[dict]) -> None:
    ages = dict()
    age_sum, age_num = 0, 0
    for student in students:
        age = student["age"]
        if age not in ages:
            ages[age] = 0
        ages[student["age"]] += 1
        age_sum += student["age"]
        age_num += 1
    age_avg = float(age_sum) / float(age_num)
    print("平均年龄: ", age_avg)
    print("年龄分布: ")

    for key, val in ages.items():
        if val != 0:
            print(f"\t{int(key)}岁有 {val} 个人.")
    print(end="\n")
    print("年龄大于18岁")
    ls=[i for i in students if i["age"]>18]
    age_num=0
    for student in ls:
        age_num+=1
        print(f"\t学号: {student["sid"]},\t姓名: {student["name"]},"
              f"\t年龄: {student["age"]}",sep="")
        # print(student)
    print(f"共计{age_num}人",end="\n")