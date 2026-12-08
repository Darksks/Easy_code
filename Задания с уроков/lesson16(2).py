import random

answers = ["Да", "Нет", "Возможно", "Спроси позже", "Определённо да"]

user = str(input("Назови мне свой вопрос путник:"))

print(f"Я отвечу: {random.choice(answers)}")