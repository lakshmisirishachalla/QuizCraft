from datetime import datetime


class Question:
    def __init__(self, text, answer, choices=None):
        self.text = text
        self.answer = answer
        self.choices = choices

    def check(self, answer):
        if self.choices:
            answer = answer.strip().upper()

            if answer in ["A", "B", "C", "D"]:
                index = ord(answer) - ord("A")
                if index < len(self.choices):
                    answer = self.choices[index]

        return answer.strip().lower() == self.answer.strip().lower()


class Deck:
    def __init__(self, name, questions):
        self.name = name
        self.questions = []

        for q in questions:
            question = Question(
                q["text"],
                q["answer"],
                q.get("choices")
            )
            self.questions.append(question)


class QuizSession:
    def __init__(self, deck):
        self.deck = deck

    def run(self):
        score = 0
        total = len(self.deck.questions)

        print("\\nStarting Quiz:", self.deck.name)
        print("-" * 40)

        for i, question in enumerate(self.deck.questions, 1):
            print(f"\\nQuestion {i}: {question.text}")

            if question.choices:
                for j, choice in enumerate(question.choices):
                    letter = chr(65 + j)
                    print(f"{letter}) {choice}")

            answer = input("Your answer: ")

            if question.check(answer):
                print("Correct answer!")
                score += 1
            else:
                print("Wrong answer!")
                print("Correct answer:", question.answer)

        result = {
            "deck": self.deck.name,
            "score": score,
            "total": total,
            "date": datetime.now().isoformat()
        }

        print("\\nQuiz Completed!")
        print(f"Your Score: {score}/{total}")

        return result
