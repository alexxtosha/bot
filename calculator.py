import random


class GoodnessCalculator:
    """Класс для вычисления процента 'хорошести'."""

    def calculate(self, user_answer: str) -> int:
        base_score = random.randint(0, 100)

        if "нет" in user_answer.lower() or "no" in user_answer.lower() or user_answer == "bad":
            base_score = max(0, base_score - 40)

        return base_score