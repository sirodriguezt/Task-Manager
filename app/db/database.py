from sqlmodel import create_engine, SQLModel

DATABASE_URL = "sqlite:///./taskassign.db"

engine = create_engine(
    DATABASE_URL,
    echo=True
)
