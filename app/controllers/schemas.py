from pydantic import BaseModel, Field

class ShortenRequest(BaseModel):
    url: str

class ShortenResponse(BaseModel):
    short_url: str = Field(alias="shortUrl")
    code: str