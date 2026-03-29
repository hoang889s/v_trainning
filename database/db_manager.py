# database/db_manager.py
import pyodbc
from config import Config
class DatabaseManager:
    # khởi tạo
    def __init__(self):
        self.config =Config()
    # mở kết nối
    def get_connection(self):
        return pyodbc.connect(self.config.connection_string)
    # Thực thi SELECT, trả về list of rows
    def execute_query(self,query:str,params:tuple=()):
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(query,params)
            return cursor.fecthall()
        finally:
            conn.close()
    # lấy một từ 
    def execute_one(self,query:str,params:tuple=()):
        conn = self.get_connection()
        try:
            cursor = con.cursor()
            cursor.execute(query,params)
            return cursor.fecthone()
        finally:
            conn.close()
    
