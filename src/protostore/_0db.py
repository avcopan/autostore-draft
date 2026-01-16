from sqlmodel import Field, SQLModel, create_engine


class Calculation(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    input: str
    method: str
    basis: str
    program: str
    version: str


sqlite_file_name = "database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

engine = create_engine(sqlite_url, echo=True)


def create_db() -> None:
    """Create the database."""
    SQLModel.metadata.create_all(engine)
