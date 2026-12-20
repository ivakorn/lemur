from typing import AsyncIterable
from dishka import Provider, Scope, provide, AnyOf
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from app.application import interfaces
from app.application.interactors import GetLinkInteractor, PutLinkInteractor
from app.config import Config
from app.infrastructure.resources.database import new_session_maker
from app.infrastructure.gateways import LinkGateway
from app.core.short_code.short_code import id_to_short_code, short_code_to_id



class AppProvider(Provider):
    @provide(scope=Scope.APP)
    def get_short_code(self) -> interfaces.GetShortCode:
        return id_to_short_code

    @provide(scope=Scope.APP)
    def get_id_by_code(self) -> interfaces.GetIdbyCode:
        return short_code_to_id

    @provide(scope=Scope.APP)
    def get_session_maker(self, config: Config) -> async_sessionmaker[AsyncSession]:
        return new_session_maker(config.postgres)

    @provide(scope=Scope.REQUEST)
    async def get_session(
        self, session_maker: async_sessionmaker[AsyncSession]
    ) -> AsyncIterable[
        AnyOf[
            AsyncSession,
            interfaces.TransactionManager,
        ]
    ]:
        async with session_maker() as session:
            yield session

    url_gateway = provide(
        LinkGateway,
        scope=Scope.REQUEST,
        provides=AnyOf[interfaces.LinkReader, interfaces.LinkWriter],
    )

    get_url_interactor = provide(GetLinkInteractor, scope=Scope.REQUEST)
    create_new_url_interactor = provide(PutLinkInteractor, scope=Scope.REQUEST)