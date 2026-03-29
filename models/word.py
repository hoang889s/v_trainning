class Word:
    def __init__(self,id:int,tienganh:str,tiengviet:str):
        self.id = id
        self.tienganh = tienganh
        self.tiengviet = tiengviet
    def to_dict(self)->dict:
        return{
            "id":self.id,
            "tienganh":self.tienganh,
            "tiengviet":self.tiengviet,
        }
    @staticmethod
    def from_row(row)->"Word":
        return Word(id=row.id, tienganh=row.tienganh, tiengviet=row.tiengviet)
    