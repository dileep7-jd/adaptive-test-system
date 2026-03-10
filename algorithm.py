import math

def update_ability(current_ability, difficulty, correct):

    result = 1 if correct else 0

    probability = 1 / (1 + math.exp(-(current_ability - difficulty)))

    learning_rate = 0.1

    new_ability = current_ability + learning_rate * (result - probability)

    # keep ability between 0.1 and 1.0
    new_ability = max(0.1, min(1.0, new_ability))

    return new_ability
def select_next_question(ability, questions):

    questions_sorted = sorted(
        questions,
        key=lambda q: abs(q["difficulty"] - ability)
    )

    return questions_sorted[0]