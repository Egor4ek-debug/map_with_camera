from typing import Protocol

from asyncpg.pgproto.pgproto import timedelta


class ITokenService(Protocol):
    def create_access_token(self, subject: str, expire_delta: timedelta) -> str: ...

    def create_refresh_token(self, subject: str, expire_delta: timedelta) -> str: ...

    def decode_token(self, token: str) -> dict: ...
