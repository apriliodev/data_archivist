#!/usr/bin/env python3

from typing import IO
import sys


def ft_ancient_text():
    if len(sys.argv) != 2:
        print("Usage:   ft_ancient_text.py <file>")
        return

    print("=== Cyber Archives Recovery ===")
    file_name = sys.argv[1]
    print(f"Accessing file '{file_name}'")
    try:
        f: IO[str] = open(file_name, "r")
    except OSError as e:
        print(f"Error opening file '{file_name}': {e}")
        return
    print("---")

    readed = f.read()
    f.close()

    print(f"\n{readed}")
    print("\n---")
    print(f"File '{file_name}' closed.")


if __name__ == "__main__":
    ft_ancient_text()
