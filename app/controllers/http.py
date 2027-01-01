from typing import Annotated
from dishka.integrations.fastapi import DishkaRoute, FromDishka
from fastapi import APIRouter, HTTPException, Path, status, Request
from fastapi.responses import RedirectResponse

from app.application.dto import NewUrlDTO
from app.application.interactors import GetLinkInteractor, PutLinkInteractor
from app.core.entities import LinkDM
from app.controllers.schemas import ShortenRequest, ShortenResponse


url_router = APIRouter(route_class=DishkaRoute)


@url_router.post("/api/shorten", status_code=status.HTTP_201_CREATED)
async def shorten_url(
    body: ShortenRequest,
    interactor: FromDishka[PutLinkInteractor],
    request: Request
) -> ShortenResponse:
    
    client_ip = request.client.host if request.client else None
    client_ip = 123456890
    accept_language = request.headers.get("accept-language")
    referer = request.headers.get("referer")
    
    dto = NewUrlDTO(
        long_url=body.url,
        client_ip=client_ip,
        accept_language=accept_language
        )
    
    short_code = await interactor(dto)

    return ShortenResponse(
        short_url=f"{referer}{short_code}",
        code=short_code,
    )


@url_router.get("/{short_code}")
async def get_url(
    short_code: Annotated[str, Path(description="short_code", title="short_code")],
    interactor: FromDishka[GetLinkInteractor],
) -> RedirectResponse:
    link: LinkDM | None = await interactor(short_code=short_code)

    if not link:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="url not found"
        )

    return RedirectResponse(
        url=link.long_url, 
        status_code=status.HTTP_302_FOUND
        )