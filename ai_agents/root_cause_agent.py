def analyze_failure(
    error_message
):

    error = error_message.lower()

    if "dashboard" in error:

        return (
            "Login successful nahi hua."
        )

    if "timeout" in error:

        return (
            "Application response timeout."
        )

    if "locator" in error:

        return (
            "Element locator changed."
        )

    if "assert" in error:

        return (
            "Application behavior mismatch."
        )

    return (
        "Unknown failure."
    )