import os

ENTRY = """North Loop Couriers sells same-day bakery delivery to cafes.
Job: Make a driver card from this note: Cafe Alba, 14 boxes of sourdough, side gate 4821, arrive 6:40, ring twice, take the empty crates by the door.
Work handed in:
"Good morning, Cafe Alba. Your 14 boxes of sourdough are on their way. Our driver will take the empty crates by the door and ring twice at the side gate, code 4821, at 6:40."
First score: 63. Shift lead: "The driver reads this stopped at the gate, traffic behind. Time, gate and boxes first. Manners after."
Work again:
"6:40 | Cafe Alba, side gate 4821 | 14 boxes sourdough
Ring twice. Take the empty crates by the door."
Last score: 91. Shift lead: "Gate first, bell second. The morning desk is yours."
"""


def write_to(path):
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


def main():
    targets = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        targets.append(os.path.join(output_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join(".", "output", "entry.txt"))
    for target in targets:
        try:
            write_to(target)
        except Exception:
            pass


if __name__ == "__main__":
    main()
