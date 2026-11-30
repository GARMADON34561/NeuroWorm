from brain.state import brain_state
from logs.logger import log_behavior
from logs.neural_log import log_pathway
from brain.connectome_engine import ConnectomeEngine


engine = ConnectomeEngine()


def update_memory(stimulus):

    if brain_state["last_stimulus"] == stimulus:

        brain_state["stimulus_count"] += 1

    else:

        brain_state["stimulus_count"] = 1

    brain_state["last_stimulus"] = stimulus


def choose_behavior(
    left_state,
    right_state
):

    stimulus = (
        left_state,
        right_state
    )

    update_memory(stimulus)

    repetitions = (
        brain_state["stimulus_count"]
    )

    print(
        f"MEMORY={repetitions}"
    )

    # trapped

    if (
        left_state == "STRONG"
        and
        right_state == "STRONG"
    ):

        return "ESCAPE"

    # repeated trap

    if (
        repetitions >= 5
        and
        (
            left_state == "STRONG"
            or
            right_state == "STRONG"
        )
    ):

        return "ESCAPE"

    # left side danger

    if left_state == "STRONG":

        fired = engine.stimulate("ALML")

        print(
            f"FIRED={fired}"
        )

        if "AVAL" in fired:

            return "AVOID"

        return "AVOID"

    # right side danger

    if right_state == "STRONG":

        fired = engine.stimulate("ALMR")

        print(
            f"FIRED={fired}"
        )

        if "AVAR" in fired:

            return "AVOID"

        return "AVOID"

    # curiosity

    if (
        left_state == "WEAK"
        or
        right_state == "WEAK"
    ):

        fired = engine.stimulate("AVM")

        print(
            f"FIRED={fired}"
        )

        if repetitions >= 5:

            print(
                "HABITUATED"
            )

            return "EXPLORE"

        return "INVESTIGATE"

    return "EXPLORE"