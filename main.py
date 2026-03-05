from question import questions as questions


def show_question(question_data):
    print(question_data["вопрос"])
    user_answer = input("Ваш ответ: ").strip().lower()

    if user_answer == question_data["ответ"].lower():
        print("Правильно!\n")
        return True
    else:
        print("Неправильно.")
        print("Правильный ответ:", question_data["ответ"], "\n")
        return False


def start_game():
    score = 0

    for question in questions:
        if show_question(question):
            score += 1

    return score


def show_result(score, total):
    print("Игра окончена!")
    print(f"Ваш результат: {score} из {total}")

    percent = (score / total) * 100
    print(f"Процент правильных ответов: {percent:.0f}%")


def main():
    print("Добро пожаловать в викторину!\n")

    total_questions = len(questions)
    score = start_game()
    show_result(score, total_questions)


main()

