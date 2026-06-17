#!/usr/bin/env python3

import sys
from typing import IO


def split_line(readed):
    lines = readed.split("\n")
    new_lines = []
    for line in lines:
        if line:
            new_lines.append(line + "#")
    new_lines = "\n".join(new_lines)
    return new_lines


def ft_stream_management():
    if len(sys.argv) != 2:
        print("Usage:   ft_stream_management.py <file>")
        return

    print("=== Cyber Archives Recovery ===")
    file_name = sys.argv[1]
    print(f"Accessing file '{file_name}'")
    try:
        f: IO[str] = open(file_name, "r")
    except OSError as e:
        sys.stderr.write(f"[STDERR] Error opening file '{file_name}': {e}")
        return
    print("---")

    readed = f.read()
    f.close()

    print(f"\n{readed}")
    print("\n---")
    print(f"File '{file_name}' closed.")
    print("\nTransform data:")
    print("---")
    new = split_line(readed)
    print(f"\n{new}")
    print("\n---")

    print("Enter new file name (or empty): ")
    file_input = sys.stdin.readline()
    sys.stdin.flush()

    if len(file_input) == 0:
        print("Not saving data")
        return
    print(f"Saving data to '{file_input}'")
    try:
        new_file: IO[str] = open(file_input, "w")
    except OSError as e:
        sys.stderr.write(f"[STDERR] Error opening file '{file_name}': {e}")
        sys.stderr.write("Data not saved.")
        return

    new_file.write(new)
    new_file.close()
    print(f"Data saved in file '{file_input}'")


if __name__ == "__main__":
    ft_stream_management()
