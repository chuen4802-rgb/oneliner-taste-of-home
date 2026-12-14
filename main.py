"""Write one home recipe line to /output/entry.txt.

The dish is Dad's fried rice; the trick is sending the soy around the
pan's hot edge instead of over the top, so it sizzles and sweetens.
"""

import os

ENTRY = (
    "Dad's fried rice tastes like home when cold rice crackles in smoking "
    "bacon fat and one spoon of soy goes around the pan's hot edge, never "
    "on top, so it sizzles sweet enough to summon the dog."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
