from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import scoped_session, sessionmaker

# Create the database engine
engine = create_engine('sqlite:///todos.db', echo=True)

# Create a scoped session
db_session = scoped_session(sessionmaker(autocommit=False,
                                         autoflush=False,
                                         bind=engine))

# Create the base class for declarative models
Base = declarative_base()
Base.query = db_session.query_property()


def init_db():
    """Initialize the database by creating all tables."""
    # Import all models here to ensure they are registered with Base
    import models
    Base.metadata.create_all(bind=engine)
    print("Database initialized successfully!")


def shutdown_session(exception=None):
    """Remove the database session at the end of the request."""
    db_session.remove()

# Made with Bob
