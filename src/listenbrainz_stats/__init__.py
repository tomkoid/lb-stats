from collections.abc import Sequence
from typing import Any
import pandas as pd

from listenbrainz_stats.args import DataArgs, get_arg_parser

from .data import process_data, generate_graphs
from .config import LIMIT
from .fetch import fetch_all_listens


def main(argv: Sequence[str] | None = None) -> None:
    args = get_arg_parser().parse_args(args=argv, namespace=DataArgs())

    raw_listens: list[dict[str, Any]] = fetch_all_listens(args.user, LIMIT)  # pyright: ignore[reportExplicitAny]
    
    if raw_listens:
        print("Processing data...")
        df_listens: pd.DataFrame = process_data(raw_listens)
        generate_graphs(df_listens, args.user)
    else:
        print("No listens found or failed to fetch data.")
