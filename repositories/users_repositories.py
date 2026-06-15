from repositories.base_repositories import BaseRepository
from db.db_connection import DataBaseConnect

class UserRepositories(BaseRepository): 
    def __init__(self, db):
        super().__init__(db=db , table_name="users")

    def get_user_leaderboad(self) -> list[dict]:
        with self.db.get_cursor() as cursor : 
            cursor.execute("SELECT username,points FROM users ORDER BY points")
            return cursor.fetchall()
        
        
                     
        
