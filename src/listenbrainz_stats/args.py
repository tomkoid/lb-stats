import argparse

class DataArgs(argparse.Namespace):
    user: str

def get_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ListenBrainz stats",
    )

    parser.add_argument("user", type=str, help="User on ListenBrainz")
    # parser.add_argument("-b", "--batch-size", type=int, default=32, help="Number of records per batch")
    # parser.add_argument("-v", "--verbose", action="store_true", help="Enable verbose debug logs")

    return parser
