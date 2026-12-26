import os

TEXT = """Company: Morning Counter, signs and notes for small bakeries.
Job: June's oven died at dawn. Write the window sign. Her regulars come for the usual loaf and will worry if the shutters stay down.
Work: "Closed today. Oven broken. Sorry. Back tomorrow."
Lead, 58: True, but June is not in it. Her regulars will read that and think she has given up. Put June and the usual loaf in the sign.
Work again: "The oven died at dawn, so no usual loaf today. I am sorry. The dough is cold and so am I, a little. Come tomorrow. I will keep yours warm. - June"
Lead, 86: There she is. Hired for the morning notes.
"""


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.append("/output")
    targets.append(os.path.join(os.getcwd(), "output"))
    written = 0
    for target in targets:
        try:
            os.makedirs(target, exist_ok=True)
            with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(TEXT)
            written += 1
        except OSError:
            pass
    if written == 0:
        raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
