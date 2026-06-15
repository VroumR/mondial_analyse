

class BaseRepository:
    def __init__(self , db, table_name : str):
        self.db = db 
        self.table_name = table_name
        

    
    def get_all(self) -> list[dict]:

        with self.db.get_cursor() as cursor : 
            cursor.execute(f"SELECT * FROM {self.table_name}")
            return cursor.fetchall()
        
    def get_by_id(self, number_id : int) -> dict | None : 
        with self.db.get_cursor() as cursor : 
            cursor.execute(f"SELECT * FROM {self.table_name} WHERE id = %s LIMIT 1", (number_id, ))
            return cursor.fetchone()
        

    def delete(self , number_id : int ) -> bool : 
        with self.db.get_cursor() as  cursor :
            cursor.execute(f"DELETE FROM {self.table_name} WHERE id = %s  ", (number_id, ))
            return cursor.rowcount > 0 
        
    
    def update(self , number_id , data : dict) -> bool :

        
        set_clause = ", ".join([f"{key} = %s" for key in data.keys()])
        values = list(data.values()) + [number_id]

        sql = f"UPDATE {self.table_name} SET {set_clause} WHERE id = %s "

        with self.db.get_cursor() as cursor : 
            cursor.execute(sql, values)
            return cursor.rowcount > 0 
            
    def create(self, data : dict ) -> int:
       
        columns = ", ".join(data.keys())
        placeholder = ", ".join(["%s"] * len(data))
        values = tuple(data.values())

        sql = f"INSERT INTO {self.table_name} ({columns}) VALUES ({placeholder}) "
        with self.db.get_cursor() as cursor :
            cursor.execute(sql , values)
            return cursor.lastrowid
            
    







