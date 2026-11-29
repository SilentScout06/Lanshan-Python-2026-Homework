if __name__ == '__main__':
    fruits = ["apple", "banana","cherry",
              "apple","banana","apple"]
    count=dict()
    for i in fruits:
        count[i]=count.get(i,0)+1 # get 给不存在的键返回 0
    print(count)