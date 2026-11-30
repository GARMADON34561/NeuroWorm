from datetime import datetime


def log_behavior(
    left,
    right,
    behavior,
    memory
):

    with open(
        "logs/behavior_log.txt",
        "a"
    ) as f:

        f.write(
            f"{datetime.now()},"
            f"{left},"
            f"{right},"
            f"{behavior},"
            f"{memory}\n"
        )