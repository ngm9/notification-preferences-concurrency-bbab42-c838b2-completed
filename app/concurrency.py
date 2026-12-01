from typing import Optional

from app.errors import InvalidIfMatch, PreconditionRequired


def etag_for(version: int) -> str:
    return f'"{version}"'


def expected_version(if_match: Optional[str]) -> int:
    if if_match is None or not if_match.strip():
        raise PreconditionRequired()

    token = if_match.strip()
    if token.startswith("W/"):
        token = token[2:].strip()
    if len(token) >= 2 and token.startswith('"') and token.endswith('"'):
        token = token[1:-1]
    if not token.isdigit():
        raise InvalidIfMatch()
    return int(token)
