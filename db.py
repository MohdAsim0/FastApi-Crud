# Import necessary functions and classes from SQLAlchemy
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Defining the database connection URL for a PostgreSQL database
# Format: postgresql://<username>:<password>@<host>:<port>/<database_name>
SQLALCHEMY_DATABASE_URL = "postgresql://postgres:asimkhan@localhost:5432/bookstore"

# Create the SQLAlchemy engine which is responsible for establishing connection with the database
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# Create a session factory that will generate new Session objects when called
# - autoflush=False: prevents automatic flush to the database
# - autocommit=False: requires you to manually commit changes
# - bind=engine: binds the session to the engine (i.e., the database)
SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)

# Create a base class for the ORM models to inherit from
# This tells SQLAlchemy that models built using this class will be mapped to database tables
Base = declarative_base()

# Dependency function to get a database session
# This is commonly used in frameworks like FastAPI with dependency injection
# - Opens a session
# - Yields it to be used in a request
# - Closes it automatically after the request is completed


def get_db():
    db = SessionLocal()  # Create a new session
    try:
        yield db  # Provide the session to be used
    finally:
        db.close()  # Always close the session after use to free resources


def create_table():
    Base.metadata.create_all(bind=engine)
