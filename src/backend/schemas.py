from typing import TypedDict


class Source(TypedDict):
    title: str
    url: str


class AskResult(TypedDict):
    answer: str
    sources: list[Source]
    warning: str | None
    found: bool