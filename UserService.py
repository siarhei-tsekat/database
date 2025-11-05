from sqlalchemy import Table

from Database import Database
from models.User import User


class UserService:
    def __init__(self, db: Database):
        self.db = db
        self.users_table = Table("users", self.db.metadata, autoload_with=self.db.engine)
        self.db.mapper_registry.map_imperatively(User, self.users_table)

    def get_all_users(self) -> list[User]:
        with self.db.get_session() as session:
            return session.query(User).all()
