from dataclasses import dataclass
from typing import List


@dataclass
class Gift:
    min_percent: int
    max_percent: int
    name: str
    image_url: str


class GiftDistributor:
    def __init__(self):
        self._catalog: List[Gift] = [
            Gift(0, 15, "Ты получил... уголек.", "https://images.unsplash.com/photo-1615818499660-32b53b44581f?w=500"),
            Gift(16, 40, "Ты получил теплые носки.", "https://images.unsplash.com/photo-1586350977771-b3b0abd50c82?w=500"),
            Gift(41, 70, "Ты получил мешок мандаринок!", "https://ru.stockfresh.com/image/4800099/sack-of-mandarin-oranges"),
            Gift(71, 95, "Ты получил новенький гаджет!", "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=500"),
            Gift(96, 99, "Ты получил золотой слиток!", "https://images.unsplash.com/photo-1610375461246-83df859d849d?w=500"),
            Gift(100, 100, "ВАУ! 100%! Вилла на Мальдивах и яхта!","images/mandarines.png"),
        ]

    def get_gift(self, score: int) -> Gift:
        for gift in self._catalog:
            if gift.min_percent <= score <= gift.max_percent:
                return gift
        return self._catalog[0]