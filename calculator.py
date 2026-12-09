import random


class GoodnessCalculator:

    def calculate(self, user_answer: str) -> int:
        base_score = random.randint(0, 100)

        if "нет" in user_answer.lower() or "no" in user_answer.lower():
            base_score = max(0, base_score - 40)

        return base_score