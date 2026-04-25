import logging
import sys
from utils import read_logs
from analyzer import analyze_logs
from decorators import timer

# Logging setup
try:
    logging.basicConfig(
        filename="app.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )
except (FileNotFoundError, PermissionError):
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[logging.StreamHandler(sys.stdout)]
    )
    logging.warning("Could not create app.log. Logging to console instead.")

@timer
def run_analyzer():
    file_path = "sample.log"

    logs = read_logs(file_path)
    levels, errors = analyze_logs(logs)

    total_logs = sum(levels.values())

    logging.info(f"Total Logs: {total_logs}")
    logging.info(f"Levels: {dict(levels)}")
    logging.info(f"Total Errors: {len(errors)}")

    report = (
        f"Total Logs: {total_logs}\n"
        f"Levels: {dict(levels)}\n"
        f"Errors: {len(errors)}\n"
    )

    # Save report
    try:
        with open("report.txt", "w") as f:
            f.write(report)
        print("Analysis complete. Check report.txt")
    except (FileNotFoundError, PermissionError):
        print("Analysis complete. Could not write report.txt")
        print(report)

if __name__ == "__main__":
    run_analyzer()

