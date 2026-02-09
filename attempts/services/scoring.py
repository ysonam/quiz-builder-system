from typing import Set


def score_single_answer(
    correct_option_id: str,
    selected_option_ids: Set[str],
) -> float:
    """
    Scoring logic for SINGLE correct answer questions.

    Rules:
    - Correct answer     -> +1
    - Skipped (no answer)->  0
    - Wrong answer       -> -1
    """

    if not selected_option_ids:
        return 0.0

    selected = next(iter(selected_option_ids))

    if selected == correct_option_id:
        return 1.0

    return -1.0


def score_multiple_answers(
    correct_option_ids: Set[str],
    all_option_ids: Set[str],
    selected_option_ids: Set[str],
) -> float:
    """
    Scoring logic for MULTIPLE correct answer questions.

    Rules:
    - Each correct option gives +1 / |C|
    - Each wrong option gives -1 / |W|
    - Skipped question gives 0
    - Final score is clamped to [-1, 1]
    """

    if not selected_option_ids:
        return 0.0

    correct_count = len(correct_option_ids)
    wrong_option_ids = all_option_ids - correct_option_ids
    wrong_count = len(wrong_option_ids)

    if correct_count == 0 or wrong_count == 0:
        return 0.0

    correct_weight = 1.0 / correct_count
    wrong_weight = 1.0 / wrong_count

    score = 0.0

    for option_id in selected_option_ids:
        if option_id in correct_option_ids:
            score += correct_weight
        else:
            score -= wrong_weight

    # Clamp score between -1 and 1
    return max(-1.0, min(1.0, score))
