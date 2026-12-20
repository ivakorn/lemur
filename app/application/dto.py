from dataclasses import dataclass


@dataclass(slots=True)
class NewUrlDTO:
    long_url: str
    client_ip: int
    accept_language: str