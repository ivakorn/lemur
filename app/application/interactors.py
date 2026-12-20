from app.application import interfaces
from app.application.dto import NewUrlDTO
from app.core import entities

#достаем из базы то что есть если есть
class GetLinkInteractor:
    def __init__(
        self,
        url_gateway: interfaces.LinkReader,
        get_id_by_code: interfaces.GetIdbyCode,
    ) -> None:
        self._url_gateway = url_gateway
        self._get_id_by_code = get_id_by_code

    async def __call__(self, short_code: str) -> entities.LinkDM | None:
        try:
            id_: int = self._get_id_by_code(short_code)
        except ValueError:
            return None
        return await self._url_gateway.read_by_id(id_)


#отправляем длинную ссылку получаем короткую
class PutLinkInteractor:
    def __init__(
        self,
        trx_manager: interfaces.TransactionManager,
        url_gateway: interfaces.LinkWriter,
        get_short_code: interfaces.GetShortCode
        
    ) -> None:
        self._trx_manager = trx_manager
        self._url_gateway = url_gateway
        self._get_short_code = get_short_code

    async def __call__(self, dto: NewUrlDTO) -> str:
        link = entities.LinkDM(
            id=0,
            long_url=dto.long_url,
            ip=1234567890,
            country="Russia"
        )
        
        id_ = await self._url_gateway.save(link)
        short_code = self._get_short_code(id_)
        await self._trx_manager.commit()
        return short_code