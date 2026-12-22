import json
import logging
from pathlib import Path
from datetime import datetime
from typing import Dict, List

logger = logging.getLogger(__name__)


class Inventory:
    def __init__(self, storage_path: str = "inventory.json"):
        self.storage_path = Path(storage_path)
        self._data: Dict[str, List[Dict]] = self._load()
        logger.info(f"Инвентарь загружен. Пользователей: {len(self._data)}")

    def _load(self) -> Dict[str, List[Dict]]:
        if self.storage_path.exists():
            try:
                with open(self.storage_path, "r", encoding="utf-8") as f:
                    raw_data = json.load(f)
                return {str(k): v for k, v in raw_data.items()}
            except (json.JSONDecodeError, ValueError) as e:
                logger.error(f"Ошибка чтения inventory.json: {e}")
                return {}
        return {}

    def _save(self):
        with open(self.storage_path, "w", encoding="utf-8") as f:
            json.dump(self._data, f, ensure_ascii=False, indent=2)

    def add_gift(self, user_id: int, score: int, gift_name: str, image_url: str):
        uid = str(user_id)

        if uid not in self._data:
            self._data[uid] = []

        gift_record = {
            "date": datetime.now().strftime("%d.%m.%Y %H:%M"),
            "score": score,
            "name": gift_name,
            "image_url": image_url,
        }

        self._data[uid].append(gift_record)
        self._save()
        logger.info(f"Подарок сохранён для {uid}: {gift_name} ({score}%)")

    def get_user_inventory(self, user_id: int) -> List[Dict]:
        uid = str(user_id)
        return self._data.get(uid, [])

    def get_stats(self, user_id: int) -> Dict:
        gifts = self.get_user_inventory(user_id)

        if not gifts:
            return {
                "total": 0,
                "avg_score": 0,
                "best_score": 0,
                "unique_gifts": 0,
            }

        scores = [g["score"] for g in gifts]
        unique_names = set(g["name"] for g in gifts)

        return {
            "total": len(gifts),
            "avg_score": round(sum(scores) / len(scores), 1),
            "best_score": max(scores),
            "unique_gifts": len(unique_names),
        }

    def clear_user_inventory(self, user_id: int):
        uid = str(user_id)
        if uid in self._data:
            del self._data[uid]
            self._save()
            logger.info(f"Инвентарь очищен для {uid}")