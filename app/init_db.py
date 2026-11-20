from app import models  # noqa: F401  (imports the tables so Base knows them)
from app.database import Base, engine


def init_db():
    Base.metadata.create_all(engine)


if __name__ == "__main__":
    init_db()
    print("Tables created")
