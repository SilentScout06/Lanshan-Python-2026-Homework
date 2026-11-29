if __name__ == '__main__':
    x=1
    while x<=10:
        print(x)
        x+=1
    print("-------------")
    for x in range(1,11):
        print(x)
    print("-------------")
    for i in range(1,11):
        if i==3:
            print("i=3")
        elif i==6:
            continue
        elif i==9:
            break
        else:
            print("i=",i)