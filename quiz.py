
import random


# Load questions from the text file
def load_questions(path):
    questions = []

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):

                line = line.strip()

                # Skip blank lines
                if not line:
                    continue

                # Check whether the line contains the separator
                if "|" not in line:
                    print(f"Warning: Skipping invalid line {line_number}")
                    continue

                parts = line.split("|", 1)

                question = parts[0].strip()
                answer = parts[1].strip()

                # Skip lines with missing question or answer
                if not question or not answer:
                    print(f"Warning: Skipping invalid line {line_number}")
                    continue

                questions.append({
                    "question": question,
                    "answer": answer
                })

    except FileNotFoundError:
        print("Error: Questions file not found!")

    return questions


# Ask a question and check the answer
def ask_question(q):
    print("\n" + q["question"])

    user_answer = input("Your answer: ").strip().lower()

    # Support multiple accepted answers separated by commas
    correct_answers = [
        answer.strip().lower()
        for answer in q["answer"].split(",")
    ]

    if user_answer in correct_answers:
        print("Correct answer!")
        return True

    else:
        print("Wrong answer!")
        print("Correct answer:", q["answer"])
        return False


# Conduct the quiz
def play_quiz(questions):
    random.shuffle(questions)

    # Ask user how many questions they want
    while True:
        try:
            count = int(input(
                f"\nHow many questions do you want? (1-{len(questions)}): "
            ))

            if 1 <= count <= len(questions):
                break

            else:
                print("Please enter a number within the available range.")

        except ValueError:
            print("Invalid input! Please enter a number.")

    selected_questions = questions[:count]

    score = 0
    wrong_answers = []

    # Ask selected questions
    for q in selected_questions:
        if ask_question(q):
            score += 1

        else:
            wrong_answers.append(q)

    # Calculate percentage
    percentage = (score / count) * 100

    # Display quiz results
    print("\n========== QUIZ RESULTS ==========")
    print("Total Questions:", count)
    print("Correct Answers:", score)
    print("Wrong Answers:", count - score)
    print("Final Score:", score, "/", count)
    print("Percentage:", round(percentage, 2), "%")

    # Review wrong answers
    if wrong_answers:
        print("\n========== ANSWER REVIEW ==========")

        for q in wrong_answers:
            print("Question:", q["question"])
            print("Correct Answer:", q["answer"])
            print()

    else:
        print("\nExcellent! All answers are correct!")


# Main program
def main():
    questions = load_questions("questions.txt")

    if not questions:
        print("No valid questions available!")
        return

    print("\n================================")
    print("       Welcome to QuizCraft!")
    print("================================")

    print("Total questions loaded:", len(questions))

    # Replay loop
    while True:
        play_quiz(questions)

        again = input("\nDo you want to play again? (y/n): ").strip().lower()

        if again == "y":
            continue

        else:
            print("\nThank you for playing QuizCraft!")
            print("Keep learning and keep improving!")
            break


# Start the program
if __name__ == "__main__":
    main()
