import os


def get_line():
    parts = [
        "I rang at 7:00.",
        "Then 4.5 kg Mili sat on my snooze button",
        "and stayed — I don't argue with a dog",
        "who models clothes for a living.",
    ]
    return " ".join(parts)


os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(get_line())
