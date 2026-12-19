import json

def load_student(path: str) -> list[dict]:
    try:
        with open(path,"r",encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
if __name__=="__main__":
    print(load_student("student.json"))