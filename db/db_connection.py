import mysql.connector
from contextlib import contextmanager


class DataBaseConnect: 
    def __init__(self):
        self.host = "127.0.0.1"
        self.user = "root"
        self.password = "FRANCEWIN"
        self.port = "3307"
        self.database = "mondial_analyse"

    
    def create_database_connection(self):
        return mysql.connector.connect(
            host=self.host,
            user= self.user,
            password= self.password,
            port= self.port
        )
    
    def get_connection(self):
        return mysql.connector.connect(
            host=self.host,
            user= self.user,
            password= self.password,
            port= self.port,
            database= self.database
        )
    
    def create_database(self):
        conn = self.create_database_connection()
        cursor = conn.cursor()

        cursor.execute("CREATE DATABASE IF NOT EXISTS mondial_analyse")
        cursor.execute("USE mondial_analyse")

        cursor.close()
        conn.close()

    
    def create_all_table(self):
        conn = self.get_connection()
        cursor= conn.cursor()

        cursor.execute("""
                    CREATE TABLE IF NOT EXISTS users(
                       id INT PRIMARY KEY AUTO_INCREMENT ,
                       username VARCHAR(50) NOT NULL , 
                       email VARCHAR(100) UNIQUE NOT NULL , 
                       password VARCHAR(100) NOT NULL , 
                       points INT NOT NULL DEFAULT 0 ,
                       join_date DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
                       )
                       """)
        
        cursor.execute("""
                    CREATE TABLE IF NOT EXISTS matches(
                       id INT PRIMARY KEY AUTO_INCREMENT ,
                       team_a VARCHAR(50) NOT NULL , 
                       team_b VARCHAR(50) NOT NULL ,
                       score_a INT DEFAULT NULL , 
                       score_b INT DEFAULT NULL , 
                       match_date DATETIME NOT NULL , 
                       stage VARCHAR(30) NOT NULL 

                       )
                    """)
        cursor.execute("""
                CREATE TABLE IF NOT EXISTS guesses(
                       id INT PRIMARY KEY AUTO_INCREMENT , 
                       user_id INT ,
                       match_id INT ,
                       guessed_score_a INT NOT NULL , 
                       guessed_score_b INT NOT NULL , 
                       point_earned INT NOT NULL DEFAULT 0
                       )
                    """)
        
        cursor.close()
        conn.close()

    @contextmanager
    def get_cursor(self, dictionary= True):
        conn = self.get_connection()
        cursor = conn.cursor(dictionary=dictionary , buffered=True)

        try : 
            yield cursor
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            cursor.close()
            conn.close()

    
    def setup(self):
        self.create_database()
        self.create_all_table()

    


