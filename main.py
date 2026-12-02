"""Pocketful of Sunshine - Cutest Kitten Picture Showdown.

Writes the AI-generated ginger kitten picture to /output/entry.png.
Standard library only: no network, no PIL, no other files read.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, DST)
    print("wrote", DST, os.path.getsize(DST), "bytes")


if __name__ == "__main__":
    main()
