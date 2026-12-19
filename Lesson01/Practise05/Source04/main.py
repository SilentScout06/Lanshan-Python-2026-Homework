from pickle import NONE


def parse_age(raw: str) -> int:
    try:
        age=int(raw)
    except ValueError:
        print("年龄必须是整数")
        return NONE
    else:
        if not 0<age<150:
            print("年龄超出合理范围")
            return NONE
        return age
    finally:
        print("parse_age结束")
if __name__ == '__main__':
    print(parse_age("22"))