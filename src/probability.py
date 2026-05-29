def calculate_probability(event_count, total_count):
    """
    Calculate basic probability.

    P(A) = Number of favorable outcomes / Total outcomes
    """

    return event_count / total_count



def conditional_probability(event_a_and_b, event_b):
    """
    Calculate conditional probability.

    P(A|B)
    """

    return event_a_and_b / event_b