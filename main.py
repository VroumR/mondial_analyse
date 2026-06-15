from fastapi import FastAPI
from contextlib import asynccontextmanager



from db.db_connection import DataBaseConnect
from repositories.base_repositories import BaseRepository
from repositories.users_repositories import UserRepositories
from repositories.matches_repositories import MatchREPO


db = DataBaseConnect()
# repo = BaseRepository(db)
user = UserRepositories(db)
match = MatchREPO(db)




@asynccontextmanager
async def lifespan(app : FastAPI):
    db.setup()
    yield 


app = FastAPI(lifespan=lifespan)


# print(user.create({"username" : "ron",
#                     "email" : "fjfhsjf@gamil.com", 
#                     "password": "ouioui"}))
# print(user.get_user_leaderboad())
# print(user.get_all())
# print(user.get_by_id(1))
print(match.get_upcoming_match())