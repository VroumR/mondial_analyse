from repositories.base_repositories import BaseRepository
from datetime import datetime

class MatchREPO(BaseRepository):
    def __init__(self, db ) :
        super().__init__(db=db, table_name="matches")

    
    def get_upcoming_match(self):
        now = datetime.now()
        print(now)