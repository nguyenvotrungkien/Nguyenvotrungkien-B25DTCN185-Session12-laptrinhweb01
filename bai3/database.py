from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
database_url = "mysql+pymysql://root:06042007@localhost:3306/fastapi"
engine = create_engine(database_url)
SessionLocal = sessionmaker(
    autoflush=False,
    autocommit=False,
    bind=engine
)
Base = declarative_base()