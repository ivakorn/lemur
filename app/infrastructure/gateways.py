from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql import text

from app.application.interfaces import LinkReader, LinkWriter
from app.core.entities import LinkDM


class LinkGateway(LinkReader, LinkWriter):
    
    def __init__(self, session: AsyncSession):
        self._session = session

    async def read_by_id(self, id_: int) -> LinkDM | None:
        query = text("SELECT * FROM links WHERE id = :id")
        result = await self._session.execute(
            statement=query,
            params={"id": id_},
        )
        row = result.fetchone()
        if not row:
            return None
        return LinkDM(
            id=row.id,
            long_url=row.long_url,
            ip=row.ip,
            country=row.country,
        )

        
    async def save(self, link: LinkDM) -> int:
        query = text(
            "INSERT INTO links (long_url, ip, country) "
            "VALUES (:long_url, :ip, :country) "
            "RETURNING id"
        )
        result = await self._session.execute(
            statement=query,
            params={
                "long_url": link.long_url,
                "ip": link.ip,
                "country": link.country,
            },
        )
        return result.scalar_one()