from abc import ABC, abstractmethod
from typing import Any
import typing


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

    def get_stats(self) -> tuple[int, int]:
        return self.index, len(self.storage)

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


class ExportPlugin(typing.Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        pass


class CSVExport:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("CSV Output:")
        print(",".join(self.field(value) for _, value in data))

    def field(self, value: str) -> str:
        if any(char in value for char in ',"\r\n'):
            return '"' + value.replace('"', '""') + '"'
        return value


class JSONExport:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        pairs = ", ".join(
                f'"item_{key}": {self.field(value)}' for key, value in data
                )
        print("JSON Output:")
        print("{" + pairs + "}")

    def field(self, data: str) -> str:
        chars = []
        for char in data:
            if char in ('"', "\\"):
                chars.append("\\" + char)
            elif ord(char) < 32:
                chars.append(f"\\u{ord(char):04x}")
            else:
                chars.append(char)
        return '"' + "".join(chars) + '"'


class DataStream:
    def __init__(self) -> None:
        self.pro: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self.pro.append(proc)

    def process_stream(self, stream: list[typing.Any]) -> None:
        for data in stream:
            for proc in self.pro:
                if proc.validate(data):
                    proc.ingest(data)
                    break
            else:
                print(
                        "DataStream error - Can't process element in stream: "
                        f"{data}"
                    )

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        for proc in self.pro:
            count = min(nb, proc.get_stats()[1])
            data = [proc.output() for _ in range(count)]
            if data:
                plugin.process_output(data)

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        if not self.pro:
            print("No processor found, no data\n")

        for proc in self.pro:
            name = type(proc).__name__.replace("Processor", " Processor")
            item, pro = proc.get_stats()
            print(
                    f"{name}: total {item} items processed, "
                    f"remaining {pro} on processor"
                )


def main() -> None:
    print("=== Code Nexus - Data Stream ===\n")
    print("Initialize Data Stream...")
    data = DataStream()
    data.print_processors_stats()
    print("\nRegistering Processors")
    data.register_processor(NumericProcessor())
    data.register_processor(TextProcessor())
    data.register_processor(LogProcessor())

    batch: list[Any] = [
            'Hello world',
            [3.14, -1, 2.71],
            [
                {'log_level': 'WARNING',
                    'log_message': 'Telnet access! Use ssh instead'},
                {'log_level': 'INFO', 'log_message': 'User wil is connected'},
            ],
            42, ['Hi', 'five'],
    ]
    print(f"Send first batch of data on stream: {batch}")
    data.process_stream(batch)
    data.print_processors_stats()

    print("\nSend 3 processed data from each processor to a CSV plugin:")
    data.output_pipeline(3, CSVExport())
    print()
    data.print_processors_stats()

    second: list[Any] = [
            21,
            ["I love AI", "LLMs are wonderful", "Stay healthy"],
            [
                {"log_level": "ERROR", "log_message": "500 server crash"},
                {"log_level": "NOTICE",
                    "log_message": "Certificate expires in 10 days"},
            ],
            [32, 42, 64, 84, 128, 168],
            "World hello",
    ]
    print(f"\nSend another batch of data: {second}")
    data.process_stream(second)
    data.print_processors_stats()
    print("\nSend 5 processed data from each processor to a JSON plugin:")
    data.output_pipeline(5, JSONExport())
    print()
    data.print_processors_stats()


if __name__ == "__main__":
    main()
