from app.db.database import engine
from app.db.base import Base

# Import models so SQLAlchemy registers them.
from app.models.vendor import Vendor


def initialize_database():
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")


if __name__ == "__main__":
    initialize_database()