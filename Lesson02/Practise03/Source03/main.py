class StudentBox:
    def __init__(self):
        self._data={}
    def add(self,sid,name):
        self._data[sid]={"name":name}
    def __len__(self):
        return len(self._data)
    def __contains__(self,sid):
        return sid in self._data
    def __iter__(self):
        return iter(self._data.values())
if __name__=="__main__":
    box=StudentBox()
    box.add("20250001","Alice")
    print(box)
    print("20250001" in box)
    for s in box:
        print(s)