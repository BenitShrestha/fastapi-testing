# app/quiz_logic.py

# Simple quiz questions per subject
QUIZ_QUESTIONS = {
    "biology": [
        {"q": "What is the powerhouse of the cell?", "a": "mitochondria"},
        {"q": "What carries genetic information?", "a": "dna"}
    ],
    "physics": [
        {"q": "Force = mass x ?", "a": "acceleration"},
        {"q": "Unit of electric current?", "a": "ampere"}
    ],
    "chemistry": [
        {"q": "H2O is?", "a": "water"},
        {"q": "Atomic number of Carbon?", "a": "6"}
    ]
}

def calculate_scores(user_answers: dict) -> dict:
    """
    user_answers example:
    {
        "biology": ["mitochondria", "dna"],
        "physics": ["acceleration", "ampere"],
        "chemistry": ["water", "6"]
    }
    """
    scores = {}
    for subject, questions in QUIZ_QUESTIONS.items():
        answers = user_answers.get(subject, [])
        correct_count = sum(
            1 for i, q in enumerate(questions) if i < len(answers) and answers[i].strip().lower() == q["a"]
        )
        scores[subject] = correct_count
    return scores
