from pydantic import BaseModel, Field, ConfigDict

class ShortenRequest(BaseModel):
    url: str

class ShortenResponse(BaseModel):
    model_config = ConfigDict(
        populate_by_name=True,
        serialize_by_alias=True, 
    )
    short_url: str = Field(alias="shortUrl")
    code: str