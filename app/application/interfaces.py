from abc import abstractmethod
from typing import Protocol
from uuid import UUID

from app.core.entities import LinkDM


class LinkWriter(Protocol):
    @abstractmethod
    async def save(self, link: LinkDM) -> int: ...


class LinkReader(Protocol):
    @abstractmethod
    async def read_by_id(self, id: int) -> LinkDM | None: ...


class GetShortCode(Protocol):
    def __call__(self, id_db: int) -> str: ...

class GetIdbyCode(Protocol):
    def __call__(self, short_code: str) -> int: ...

class TransactionManager(Protocol):
    @abstractmethod
    async def commit(self) -> None: ...