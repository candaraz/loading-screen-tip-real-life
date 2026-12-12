"""One loading screen tip for surviving everyday adult life."""

import os

TIP = (
    "Remember: you cannot pause adult life, but you can stand in the kitchen "
    "eating shredded cheese until the feeling passes."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TIP)


if __name__ == "__main__":
    main()
