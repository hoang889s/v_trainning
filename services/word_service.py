from database.db_manager import DatabaseManager
from models.word import Word
class WordService:
    def __init__(self):
        self.db = DatabaseManager()
    # lay tat ca
    def get_all(self)->list[dict]:
        rows = self.db.execute_query("SELECT id, tienganh, tiengviet FROM tuvung")
        return [Word.from_row(r).to_dict() for r in rows]
    # lay ngau nhien
    def get_random(self)->dict|None:
        # tạo một giá trị ngẫu nhiên củ thể câu truy vấn như sau "lấy giá trị đầu tiên từ bảng tuvung tạo giá trị ngẫu nhiên cho mỗi dòng"
        row = self.db.execute_one("""
                SELECT TOP 1 id,tienganh,tiengviet
                FROM tuvung
                ODER BY NEWID()
        """)
        return Word.from_row(row).to_dict() if row else None
    # tim kiêm
    def search(self,keyword:str)->list[dict]:
        rows = self.db.execute_query("""
            SELECT id,tienganh,tiengviet
            FROM tuvung
            WHERE tienganh LIKE ? OR tiengviet LIKE ?
        """,(f"%{keyword}%", f"%{keyword}%"))
        return [Word.from_row(r).to_dict() for r in rows]

