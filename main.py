import os

ENTRY = """Crumb & Counter sells window signs to small bakeries.
Job: June's oven died at dawn. Write the sign for her door today.
First sign:
"Closed today. Oven broken. Sorry."
Score: 57. Lead: "True, and nobody is in it. Put June in the sign, and the usual loaf her regulars came for."
Second sign:
"June's oven died at dawn, so there is no usual loaf today.
The dough is still cold in the fridge, waiting.
June says: I hate turning you away hungry.
Come back tomorrow. She will be up before you, trying again."
Score: 91. Lead: "Hired. Cold dough, warm window. That is the job."
"""


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
