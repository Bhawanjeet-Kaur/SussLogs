
from pathlib import Path


class LinuxLogCollector:
    """
    Reads Linux authentication logs and returns
    individual log entries.
    """

    def __init__(self, log_path: str):
        self.log_path = Path(log_path)

    def collect(self):
        """Read and yield log entries."""

        if not self.log_path.exists():
            raise FileNotFoundError(
                f"Log file not found: {self.log_path}"
            )

        with self.log_path.open(
            "r",
            encoding="utf-8",
            errors="replace"
        ) as log_file:

            for line in log_file:
                line = line.strip()

                if line:
                    yield line


def main():

    project_root = Path(__file__).resolve().parents[2]

    log_path = project_root / "sample_logs" / "auth.log"

    collector = LinuxLogCollector(log_path)

    print("================================")
    print("       SUSSLOGS")
    print("      LINUX LOG COLLECTOR")
    print("================================")

    event_count = 0

    for event in collector.collect():
        print(event)
        event_count += 1

    print("\n================================")
    print(f"Total log entries collected: {event_count}")
    print("================================")


if __name__ == "__main__":
    main()

