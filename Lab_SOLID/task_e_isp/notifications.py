from typing import Protocol


class Notifier(Protocol):
    def send(self, message: str) -> None: ...


class EmailNotifier:
    def send(self, message: str) -> None:
        print("EMAIL:", message)


class ConsoleNotifier:
    def send(self, message: str) -> None:
        print("CONSOLE:", message)
