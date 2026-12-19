from student import add_student, find_student, delete_student
from utils import load_students, save_students


def test_basic() -> None:
    students: list[dict] = []
    add_student(students, "20250001", "张三", 18)
    assert find_student(students, "20250001")["name"] == "张三"
    assert find_student(students, "99999999") is None
    assert delete_student(students, "20250001") is True
    assert len(students) == 0
    print("全部通过")


if __name__ == "__main__":
    test_basic()