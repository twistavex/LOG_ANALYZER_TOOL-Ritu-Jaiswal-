def read_logs(file_path):
    """Generator to read logs from a file."""
    try:
        with open(file_path, 'r') as file:
            for line in file:
                yield line.strip()
    except FileNotFoundError:
        print("Log file not found.")