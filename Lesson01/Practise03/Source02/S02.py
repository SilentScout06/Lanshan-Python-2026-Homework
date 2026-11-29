if __name__ == '__main__':
    labs=lambda x: (x if x>=0 else -x)
    n=int(input())
    for i in range(n):
        x=int(input())
        print(labs(x))
