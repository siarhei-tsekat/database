from sqlalchemy import create_engine, MetaData
from sqlalchemy.orm import registry, Session, sessionmaker


class Database:
    def __init__(self, url: str):
        self.engine = create_engine(url)
        self.metadata = MetaData()
        self.mapper_registry = registry()
        self.Session = sessionmaker(bind=self.engine)

    def get_session(self) -> Session:
        return self.Session()
