from student import add_student, find_student
from utils import load_students, save_students
from student import delete_student, update_student
from student import statistic_student

DATA_FILE = "students.json"


def main() -> None:
    students = load_students(DATA_FILE)

    while True:
        choice = input("1.添加 2.删除 3.更改 4.查找 5.统计 6.退出 > ").strip()
        if choice == "1":
            sid = input("学号: ").strip()
            s = find_student(students, sid)
            if s: # 2. 学号重复时拒绝添加
                print("学号重复,不能添加")
                continue
            name = input("姓名: ").strip()
            age = int(input("年龄: "))          # 别忘了转成整数
            add_student(students, sid, name, age)
            save_students(students, DATA_FILE)
            print(f"已添加 {name}")
        elif choice == "2": # 1. 删除功能
            sid = input("学号: ").strip()
            s = delete_student(students, sid)
            print("删除成功" if s else "未找到,删除失败")
            save_students(students, DATA_FILE)
        elif choice == "3": # 1. 替换(名字,年龄)功能
            sid = input("原学号: ").strip()
            s =find_student(students, sid)
            if s:
                print("学号存在")
            else:
                print("学号不存在")
                continue
            name2 = input("新名字: ").strip()
            age2 = int(input("新年龄: ").strip())
            kwd={"name":name2,"age":age2}
            s = update_student(students, sid,**kwd)
            save_students(students, DATA_FILE)
            print("修改成功")
        elif choice == "4":
            sid = input("学号: ").strip()
            s = find_student(students, sid)
            print(s if s else "未找到")
        elif choice == "5": # 3. 统计功能
            statistic_student(students)

        else:
            break


if __name__ == "__main__":
    main()