from __future__ import annotations

from typing import Protocol


class Formatter(Protocol):
    def format(self, level: str, message: str) -> str:
        ...


class JSONFormatter:
    def format(self, level: str, message: str) -> str:
        return f'{{"level": "{level}", "message": "{message}"}}'


class TextFormatter:
    def format(self, level: str, message: str) -> str:
        return f'[{level}] {message}'


class Logger:
    def __init__(self, formatter: Formatter):
        self.formatter = formatter

    def emit(self, level: str, message: str) -> str:
        return self.formatter.format(level, message)