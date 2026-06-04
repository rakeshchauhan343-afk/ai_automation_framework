from utils.logger import test_steps


def generate_ai_steps():

    if not test_steps:

        return "No Steps Captured"

    result = ""

    for index, step in enumerate(test_steps, start=1):

        result += f"{index}. {step}\n"

    return result