from shared.db import Base
from shared.db import engine

# Import every SQLAlchemy entity here
from storage.entities import TrackedEvent


def create_tables():
    Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    create_tables()
    print("✅ Database tables created successfully.")