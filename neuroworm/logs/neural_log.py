from datetime import datetime


def log_pathway(pathway):

    with open(
        "logs/neural_log.txt",
        "a"
    ) as f:

        f.write(
            f"{datetime.now()} : "
            f"{pathway}\n"
        )