
import time

def countdown(seconds):
    while seconds >= 0:
        print(f"Starting in {seconds}...", end="\r")
        time.sleep(1)
        seconds -= 1
    print("\nQuiz Started!\n")


def run_quiz():
    print("*********** Welcome to the Quiz ***********\n")

    questions = [
        {
            "question": "1) What is the extension of Python files?",
            "options": ["A) .py", "B) .python", "C) .pt", "D) .p"],
            "answer": "A"
        },
        {
            "question": "2) Which keyword defines a function in Python?",
            "options": ["A) func", "B) define", "C) def", "D) function"],
            "answer": "C"
        },
        {
            "question": "3) What does == do?",
            "options": ["A) Assigns", "B) Compares", "C) Subtracts", "D) None"],
            "answer": "B"
        }
    ]

    score = 0

    for q in questions:
        print(q["question"])
        for opt in q["options"]:
            print(opt)

        user_ans = input("Your answer (A/B/C/D): ").upper()

        if user_ans == q["answer"]:
            score += 1
            print("Correct!\n")
        else:
            print("Wrong!\n")

    print("Your Score:", score, "/", len(questions))


# Run countdown first
countdown(5)   # 5 seconds countdown

# Start quiz
run_quiz()

