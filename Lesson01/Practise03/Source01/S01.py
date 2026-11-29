def hello():
    print("Hello World")
def Info(name,age=18):
    print("Name:{0}, Age:{1}.".format(name,age))
if __name__ == '__main__':
    hello()
    Info("Lsyu")
    Info("Lsyu",19)