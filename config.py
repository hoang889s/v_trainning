from dotenv import load_dotenv
import os
# đọc file env
load_dotenv() 
# thực hiện xây dựng cấu hình kết nối
class Config:
    DEBUG = True
    DB_DRIVER = os.getenv("DB_DRIVER","ODBC Driver 17 for SQL Server")
    DB_SERVER = os.getenv("DB_SERVER","localhost")
    DB_NAME = os.getenv("DB_NAME","dulieutuvung")
    DB_USER = os.getenv("DB_USER","sa")
    DB_PASSWORD = os.getenv("DB_PASSWORD","")
    @property
    def connection_string(self):
        return(
            f"DRIVER={self.DB_DRIVER};"
            f"SERVER={self.DB_SERVER};"
            f"DATABASE={self.DB_NAME};"
            f"UID={self.DB_USER};"
            f"PWD={self.DB_PASSWORD};"
        )