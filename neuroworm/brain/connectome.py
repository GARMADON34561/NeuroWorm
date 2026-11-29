from brain.neuron import Neuron


neurons = {

    # sensory

    "PLML": Neuron(threshold=2),
    "PLMR": Neuron(threshold=2),

    "ALML": Neuron(threshold=2),
    "ALMR": Neuron(threshold=2),

    "AVM": Neuron(threshold=2),

    # interneurons

    "PVCL": Neuron(threshold=2),
    "PVCR": Neuron(threshold=2),

    # command

    "AVAL": Neuron(threshold=2),
    "AVAR": Neuron(threshold=2),

    "AVBL": Neuron(threshold=2),
    "AVBR": Neuron(threshold=2),

    # escape

    "RIM": Neuron(threshold=2)
}



connections = [

    {
        "from": "ALML",
        "to": "PVCL",
        "weight": 2
    },

    {
        "from": "ALMR",
        "to": "PVCR",
        "weight": 2
    },

    {
        "from": "PVCL",
        "to": "AVAL",
        "weight": 2
    },

    {
        "from": "PVCR",
        "to": "AVAR",
        "weight": 2
    },

    {
        "from": "PLML",
        "to": "AVBL",
        "weight": 2
    },

    {
        "from": "PLMR",
        "to": "AVBR",
        "weight": 2
    },

    {
        "from": "AVM",
        "to": "PVCL",
        "weight": 2
    }
]


def explore():

    if neurons["AVBL"].stimulate():

        print("AVBL FIRED")

        return "EXPLORE"

    return "WAIT"


def investigate():

    if neurons["AVM"].stimulate():

        print("AVM FIRED")

        return "INVESTIGATE"

    return "WAIT"


def avoid():

    if neurons["ALML"].stimulate():

        print("ALML FIRED")

        if neurons["PVCL"].stimulate(2):

            print("PVCL FIRED")

            if neurons["AVAL"].stimulate(2):

                print("AVAL FIRED")

                return "AVOID"

    return "WAIT"


def escape():

    if neurons["PVCL"].stimulate(2):

        if neurons["RIM"].stimulate(2):

            print("RIM FIRED")

            return "ESCAPE"

    return "WAIT"