import argparse

from keyword_search import cleanup_text, search_command


def main() -> None:
    parser = argparse.ArgumentParser(description="Keyword Search CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    _search_parser = subparsers.add_parser(
        "search", help="Search movies using keywords"
    ).add_argument("query", type=str, help="Search query")

    args = parser.parse_args()

    match args.command:
        case "search":
            results = search_command(cleanup_text(args.query))
            print(f"Searching for: {args.query}")
            for i, r in enumerate(results, 1):
                print(f"{i}. {r['title']}")
        case _:
            parser.print_help()


if __name__ == "__main__":
    main()
