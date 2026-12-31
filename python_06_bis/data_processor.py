from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
    def __init__(self) -> None:
        self.storage: list[tuple[int, str]] = []
        self.index = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if not self.storage:
            raise IndexError("No data to output")
        return self.storage.pop(0)

    def store(self, data: str) -> None:
        self.storage.append((self.index, data))
        self.index += 1


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            return all(isinstance(item, (int, float)) for item in data)
        return isinstance(data, (int, float))

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")

        items = data if isinstance(data, list) else [data]
        for item in items:
            self.store(str(item))


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            return all(isinstance(item, str) for item in data)
        return isinstance(data, str)

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")

        items = data if isinstance(data, list) else [data]
        for item in items:
            self.store(item)


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        entries = data if isinstance(data, list) else [data]
        return all(
                isinstance(entry, dict)
                and all(
                    isinstance(key, str) and isinstance(value, str)
                    for key, value in entry.items()
                    )
                for entry in entries
                )

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Imporper log data")

        items = data if isinstance(data, list) else [data]
        for item in items:
            self.store(": ".join(item.values()))


def test_num() -> None:
    print("\nTesting Numeric Processor...")
    pro = NumericProcessor()
    print(f" Trying to validate input '42': {pro.validate(42)}")
    print(f" Trying to validate input 'Hello': {pro.validate('Hello')}")
    print(" Test invalid ingestion of string 'foo' without prior validation:")
    try:
        pro.ingest("foo")
    except ValueError as err:
        print(f" Got exception: {err}")
    data: list[int | float] = [1, 2, 3, 4, 5]
    print(f" Processing data: {data}")
    pro.ingest(data)
    print(" Extracting 3 values...")
    for _ in range(3):
        index, item = pro.output()
        print(f" Numeric value {index}: {item}")


def test_text() -> None:
    print("\nTesting Text Processor...")
    pro = TextProcessor()
    print(f" Trying to validate input '42': {pro.validate(42)}")
    data: list[str] = ['Hello', 'Nexus', 'World']
    print(f" Processing data: {data}")
    pro.ingest(data)
    print(" Extracting 1 value...")
    for _ in range(1):
        index, item = pro.output()
        print(f" Text value {index}: {item}")


def test_log() -> None:
    print("\nTesting Log Processor...")
    pro = LogProcessor()
    print(f" Trying to validate input 'Hello': {pro.validate('Hello')}")
    data: dict[str, str] | list[dict[str, str]] = [
        {"log_level": "NOTICE", "log_message": "Connection to server"},
        {"log_level": "ERROR", "log_message": "Unauthorized access!!"},
    ]
    print(f" Processing data: {data}")
    pro.ingest(data)
    print(" Extracting 2 values...")
    for _ in range(2):
        index, item = pro.output()
        print(f" Log entry {index} : {item}")


def main() -> None:
    print("=== Code Nexus - Data Processor ===")
    test_num()
    test_text()
    test_log()


if __name__ == "__main__":
    main()
