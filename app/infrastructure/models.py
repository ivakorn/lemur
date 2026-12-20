import sqlalchemy as sa
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column


class Base(DeclarativeBase):
    pass


class Link(Base):
    __tablename__ = "links"

    id: Mapped[int] = mapped_column(
        "id",
        sa.BIGINT,
        primary_key=True,
    )
    long_url: Mapped[str]
    ip: Mapped[int]
    country: Mapped[str]