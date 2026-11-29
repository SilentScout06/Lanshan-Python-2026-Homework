if __name__ == '__main__':
    n=int(input())
    ls=list([])
    for i in range(0,n):
        x=str(input())
        ls.append(x)
    cmp=lambda x:len(x)
    print(sorted(ls,key=cmp,reverse=True))