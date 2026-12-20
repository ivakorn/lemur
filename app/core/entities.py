from dataclasses import dataclass


@dataclass(slots=True)
class LinkDM:
    id: int
    long_url: str
    ip: int
    country: str
    #clicks: int
    #created_at: str