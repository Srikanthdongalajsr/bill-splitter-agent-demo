"""Command line: python -m splitter.cli <total> <person> [<person> ...]"""
import argparse

from .core import split_equal


def main():
    parser = argparse.ArgumentParser(description="Split a bill equally.")
    parser.add_argument("total", type=float, help="bill amount, e.g. 1200")
    parser.add_argument("people", nargs="+", help="names of the people sharing the bill")
    args = parser.parse_args()

    for person, share in split_equal(args.total, args.people).items():
        print(f"{person:<10} pays {share:>10.2f}")


if __name__ == "__main__":
    main()
