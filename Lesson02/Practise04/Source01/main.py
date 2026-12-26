import json
from pathlib import Path

class StudentRepo:
    def __init__(self,path):
        self.path=Path(path)
        self.path.parent.mkdir(parents=True,exist_ok=True)
            # 目录不存在就建好
        self._data={}
        def add(self,record):
            self